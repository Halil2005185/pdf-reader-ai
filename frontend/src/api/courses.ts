import { api } from './client'
import type { Course } from '../types'

export const getCourses = () => api<Course[]>('/courses')

export const createCourse = (name: string) =>
  api<Course>('/courses', { method: 'POST', body: JSON.stringify({ name }) })
