import { initMuPDFWebViewer } from '/node_modules/mupdf-webviewer/index.js';

async function main() {
  // https://webviewer-docs.mupdf.com/api-reference/introduction
  const webViewer = await initMuPDFWebViewer("#viewer", "https://files.samplepdf.org/sample-50-pages.pdf");

  webViewer.toast.show({ type: "success", content: "PDF Loaded" });

  webViewer.addEventListener(webViewer.refs.event.type.TEXT_SELECTION_CHANGE, async (_event) => {
    const selected = await webViewer.text.getSelected()

    if (selected) {
      webViewer.toast.show({ type: "success", content: `Selected Text: ${selected.text}` });

      console.log(`Selected Text: ${selected.text}`)
      console.log(`Page Number: ${selected.pageIndex}`)
      console.log("Rects: ", selected.rects)

      emitEvent("pdf-text-selected")
    }
  })
}

document.addEventListener("DOMContentLoaded", main)

