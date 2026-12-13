import { useEffect, useState } from 'react'
import { createCourse, getCourses } from './api/courses'
import type { Course } from './types'
import CourseSidebar from './components/CourseSidebar'
import CourseView from './components/CourseView'

export default function App() {
  const [courses, setCourses] = useState<Course[]>([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState<string | null>(null)
  const [selectedId, setSelectedId] = useState<number | null>(null)

  useEffect(() => {
    getCourses()
      .then(setCourses)
      .catch((e: Error) => setError(e.message))
      .finally(() => setLoading(false))
  }, [])

  async function handleAdd(name: string) {
    setError(null)
    try {
      const course = await createCourse(name)
      setCourses((prev) => [course, ...prev])
      setSelectedId(course.id)
    } catch (e) {
      setError((e as Error).message)
    }
  }

  const selected = courses.find((c) => c.id === selectedId) ?? null

  return (
    <div className="layout">
      <CourseSidebar
        courses={courses}
        loading={loading}
        selectedId={selectedId}
        onSelect={setSelectedId}
        onAdd={handleAdd}
      />
      <main className="main">
        {error && (
          <div className="error" role="alert">
            {error}
            <button onClick={() => setError(null)} aria-label="Dismiss">×</button>
          </div>
        )}
        <CourseView course={selected} />
      </main>
    </div>
  )
}
