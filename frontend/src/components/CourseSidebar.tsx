import type { Course } from '../types'
import AddCourseForm from './AddCourseForm'

interface Props {
  courses: Course[]
  loading: boolean
  selectedId: number | null
  onSelect: (id: number) => void
  onAdd: (name: string) => Promise<void>
}

export default function CourseSidebar({ courses, loading, selectedId, onSelect, onAdd }: Props) {
  return (
    <aside className="sidebar">
      <div className="brand">
        <span className="brand-mark">PR</span>
        <span className="brand-name">PDF Reader AI</span>
      </div>

      <p className="section-label">Courses</p>

      <nav className="course-list">
        {loading && <p className="muted small">Loading…</p>}
        {!loading && courses.length === 0 && (
          <p className="muted small">No courses yet. Add your first one below.</p>
        )}
        {courses.map((c) => (
          <button
            key={c.id}
            className={`course-item ${c.id === selectedId ? 'active' : ''}`}
            onClick={() => onSelect(c.id)}
          >
            <span className="course-dot" />
            <span className="course-name">{c.name}</span>
          </button>
        ))}
      </nav>

      <AddCourseForm onAdd={onAdd} />
    </aside>
  )
}
