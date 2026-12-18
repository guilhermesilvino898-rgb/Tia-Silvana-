package br.com.tiasilvana.reforco

import android.annotation.SuppressLint
import android.os.Bundle
import android.view.View
import android.webkit.WebChromeClient
import android.webkit.WebResourceRequest
import android.webkit.WebView
import android.webkit.WebViewClient
import android.widget.ProgressBar
import android.widget.LinearLayout
import android.widget.TextView
import androidx.appcompat.app.AppCompatActivity
import com.chaquo.python.Python
import com.chaquo.python.android.AndroidPlatform

class MainActivity : AppCompatActivity() {
    private lateinit var webView: WebView
    private lateinit var status: TextView
    private lateinit var progress: ProgressBar
    private var serverStarted = false

    @SuppressLint("SetJavaScriptEnabled")
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        val root = LinearLayout(this).apply { orientation = LinearLayout.VERTICAL }
        status = TextView(this).apply {
            text = "Preparando o Reforço Escolar..."
            textSize = 15f
            setPadding(24, 18, 24, 18)
        }
        progress = ProgressBar(this, null, android.R.attr.progressBarStyleHorizontal).apply {
            isIndeterminate = true
        }
        webView = WebView(this).apply {
            settings.javaScriptEnabled = true
            settings.domStorageEnabled = true
            settings.allowFileAccess = false
            settings.allowContentAccess = false
            settings.javaScriptCanOpenWindowsAutomatically = false
            webChromeClient = WebChromeClient()
            webViewClient = object : WebViewClient() {
                override fun shouldOverrideUrlLoading(view: WebView, request: WebResourceRequest): Boolean {
                    val url = request.url.toString()
                    return !(url.startsWith("http://127.0.0.1:8765/") || url.startsWith("https://"))
                }
                override fun onPageFinished(view: WebView, url: String) {
                    status.visibility = View.GONE
                    progress.visibility = View.GONE
                }
                override fun onReceivedError(view: WebView, request: WebResourceRequest, error: android.webkit.WebResourceError) {
                    if (request.isForMainFrame) {
                        status.visibility = View.VISIBLE
                        status.text = "Não foi possível iniciar o sistema. Feche e abra o aplicativo novamente.\n\n" + error.description
                    }
                }
            }
        }
        root.addView(status)
        root.addView(progress)
        root.addView(webView, LinearLayout.LayoutParams(-1, 0, 1f))
        setContentView(root)
        startEmbeddedDjango()
    }

    private fun startEmbeddedDjango() {
        Thread {
            try {
                if (!Python.isStarted()) Python.start(AndroidPlatform(this))
                val archive = java.io.File(filesDir, "django_project.zip")
                if (!archive.exists()) assets.open("django_project.zip").use { input ->
                    archive.outputStream().use { output -> input.copyTo(output) }
                }
                val module = Python.getInstance().getModule("mobile_server")
                module.callAttr("start_server", filesDir.absolutePath)
                serverStarted = true
                runOnUiThread {
                    status.text = "Iniciando banco de dados local..."
                    webView.loadUrl("http://127.0.0.1:8765/")
                }
            } catch (error: Exception) {
                runOnUiThread {
                    status.visibility = View.VISIBLE
                    progress.visibility = View.GONE
                    status.text = "Falha ao iniciar o servidor local:\n${error.message}"
                }
            }
        }.start()
    }

    override fun onBackPressed() {
        if (::webView.isInitialized && webView.canGoBack()) webView.goBack() else super.onBackPressed()
    }
}
