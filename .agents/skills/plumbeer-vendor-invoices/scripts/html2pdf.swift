// Render a saved HTML page to a one-file PDF with macOS WebKit, page scripts off.
// Usage: swift html2pdf.swift <input.html> <output.pdf> <base-url>
import Cocoa
import WebKit

let args = CommandLine.arguments
guard args.count == 4, let base = URL(string: args[3]) else {
    print("usage: html2pdf.swift <input.html> <output.pdf> <base-url>")
    exit(64)
}
let output = URL(fileURLWithPath: args[2])
guard !FileManager.default.fileExists(atPath: output.path) else {
    print("refusing to overwrite \(output.path)")
    exit(73)
}
let html = try String(contentsOf: URL(fileURLWithPath: args[1]), encoding: .utf8)

final class Printer: NSObject, WKNavigationDelegate {
    let output: URL
    init(_ output: URL) { self.output = output }

    func webView(_ webView: WKWebView, didFinish navigation: WKNavigation!) {
        // Give images (logo, barcode) a moment to paint.
        DispatchQueue.main.asyncAfter(deadline: .now() + 3) {
            webView.createPDF { result in
                do {
                    try result.get().write(to: self.output, options: .withoutOverwriting)
                    exit(0)
                } catch {
                    print(error)
                    exit(1)
                }
            }
        }
    }
}

let app = NSApplication.shared
app.setActivationPolicy(.prohibited)
let config = WKWebViewConfiguration()
config.defaultWebpagePreferences.allowsContentJavaScript = false
let webView = WKWebView(frame: NSRect(x: 0, y: 0, width: 900, height: 1200), configuration: config)
let printer = Printer(output)
webView.navigationDelegate = printer
webView.loadHTMLString(html, baseURL: base)
DispatchQueue.main.asyncAfter(deadline: .now() + 60) {
    print("timeout")
    exit(2)
}
app.run()
