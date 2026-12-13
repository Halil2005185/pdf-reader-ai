import { useState, type FormEvent } from 'react'

interface Props {
  onAdd: (name: string) => Promise<void>
}

export default function AddCourseForm({ onAdd }: Props) {
  const [name, setName] = useState('')
  const [saving, setSaving] = useState(false)

  async function handleSubmit(e: FormEvent) {
    e.preventDefault()
    const trimmed = name.trim()
    if (!trimmed || saving) return
    setSaving(true)
    try {
      await onAdd(trimmed)
      setName('')
    } finally {
      setSaving(false)
    }
  }

  return (
    <form className="add-course" onSubmit={handleSubmit}>
      <input
        value={name}
        onChange={(e) => setName(e.target.value)}
        placeholder="New course name"
        aria-label="New course name"
        maxLength={120}
      />
      <button type="submit" disabled={!name.trim() || saving}>
        {saving ? '…' : 'Add'}
      </button>
    </form>
  )
}
