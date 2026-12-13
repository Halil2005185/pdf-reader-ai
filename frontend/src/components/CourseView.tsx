import type { Course } from '../types'

interface Props {
  course: Course | null
}

export default function CourseView({ course }: Props) {
  if (!course) {
    return (
      <div className="empty">
        <h1>Study smarter with your lecture PDFs</h1>
        <p className="muted">
          Create a course on the left, upload your PDFs, then ask questions and get answers with
          page references.
        </p>
      </div>
    )
  }

  const created = new Date(course.created_at).toLocaleDateString()

  return (
    <div className="course-view">
      <header className="course-header">
        <div>
          <h1>{course.name}</h1>
          <p className="muted small">Created {created}</p>
        </div>
      </header>

      <section className="panel">
        <h2>Documents</h2>
        <div className="dropzone">
          <p>PDF upload is coming next</p>
          <p className="muted small">Waiting for the backend endpoint: POST /documents/upload</p>
        </div>
      </section>

      <section className="panel">
        <h2>Chat</h2>
        <p className="muted small">Ask questions about this course once your PDFs are uploaded.</p>
      </section>
    </div>
  )
}
