// Check that a password-protected PDF contains the expected texts. Never writes a copy.
// Usage: swift check_pdf.swift <file.pdf> <password> <text> [<text> ...]
import PDFKit

let args = CommandLine.arguments
guard args.count >= 4, let doc = PDFDocument(url: URL(fileURLWithPath: args[1])) else {
    print("usage: check_pdf.swift <file.pdf> <password> <text> [<text> ...]")
    exit(64)
}
if doc.isLocked && !doc.unlock(withPassword: args[2]) {
    print("FAIL: wrong password")
    exit(1)
}
let body = doc.string ?? ""
let missing = args.dropFirst(3).filter { !body.contains($0) }
print(missing.isEmpty ? "OK: all texts found" : "FAIL: missing \(missing.joined(separator: ", "))")
exit(missing.isEmpty ? 0 : 1)
