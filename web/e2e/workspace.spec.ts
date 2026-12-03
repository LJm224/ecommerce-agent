import { test, expect } from '@playwright/test'

test('物流追问、记录恢复和新会话', async ({ page }) => {
  await page.goto('/')
  await page.getByRole('button', { name: '查询物流' }).click()
  const log = page.getByRole('list', { name: '对话记录' })
  await expect(log).toContainText('请补充订单号')
  await page.getByRole('textbox', { name: '客服消息' }).fill('DEMO-1001')
  await page.getByRole('button', { name: '发送', exact: true }).click()
  await expect(log).toContainText('分拨中心')
  await page.reload()
  await expect(log).toContainText('分拨中心')
  await page.getByRole('button', { name: '新会话' }).click()
  await expect(page.getByRole('heading', { name: '有什么可以帮你？' })).toBeVisible()
  await expect(log).toHaveCount(0)
})

test('知识来源、筛选无命中和历史导航', async ({ page }) => {
  await page.goto('/')
  await page.getByRole('link', { name: /知识检索/ }).click()
  await page.getByRole('button', { name: '检索', exact: true }).click()
  await expect(page.locator('.hit')).toContainText('POL-SHIP-01')
  await page.getByText('筛选条件（可选）').click()
  await page.getByLabel('商品编码').fill('NO-MATCH')
  await page.getByRole('button', { name: '检索', exact: true }).click()
  await expect(page.getByText('没有匹配的资料')).toBeVisible()
  await page.goBack()
  await expect(page.getByRole('heading', { name: '客服对话工作台' })).toBeVisible()
})

test('订单明细与访问边界', async ({ page }) => {
  await page.goto('/#aftersales')
  await page.getByRole('button', { name: '查询', exact: true }).click()
  await expect(page.locator('.order-file')).toContainText('¥39.90')
  await page.getByLabel('订单号', { exact: true }).fill('DEMO-2002')
  await page.getByRole('button', { name: '查询', exact: true }).click()
  await expect(page.getByRole('alert')).toContainText('未找到可访问的记录')
  await expect(page.locator('.order-file')).toHaveCount(0)
  expect(
    await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth),
  ).toBeTruthy()
})
