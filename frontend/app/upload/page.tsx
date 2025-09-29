"use client"

import { useState } from "react"

export default function UploadPage() {
  const [file, setFile] = useState<File | null>(null)

const handleUpload = async () => {
  if (!file) return
  const formData = new FormData()
  formData.append("file", file)

  const res = await fetch("/api/upload", {
    method: "POST",
    body: formData,
  })
  const data = await res.json()
  console.log("Upload response:", data)
  alert("File uploaded successfully!")
}


  return (
    <div className="p-8">
      <h2 className="text-2xl font-bold mb-4">Upload PDF</h2>
      <input
        type="file"
        accept="application/pdf"
        onChange={(e) => setFile(e.target.files?.[0] || null)}
        className="mb-4"
      />
      <button
        onClick={handleUpload}
        className="bg-blue-600 text-white px-4 py-2 rounded-lg"
      >
        Upload
      </button>
    </div>
  )
}
