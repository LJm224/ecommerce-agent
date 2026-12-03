export async function api<T>(route: string, method = 'GET', data?: unknown): Promise<T> {
  const res = await fetch('/api/v1' + route, {
    method,
    headers: data ? { 'Content-Type': 'application/json' } : {},
    body: JSON.stringify(data),
  })
  if (!res.ok)
    throw new Error(res.status === 404 ? '未找到可访问的记录' : '请求失败（' + res.status + '）')
  return res.json()
}
export const explain = (e: unknown) =>
  e instanceof Error ? e.message : '请求失败，请检查 API 是否启动。'
