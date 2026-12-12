// functions/api/inquiry.ts — Cloudflare Function 询盘接收
// 部署后自动挂载到 /api/inquiry

interface Env {
  RESEND_API_KEY: string;
  INQUIRY_TO: string;
}

export const onRequestPost: PagesFunction<Env> = async ({ request, env }) => {
  // 1. Honeypot 检查（隐藏字段，Bot 才会填）
  const data = await request.formData();
  const honeypot = data.get('website') || '';
  if (honeypot) {
    // 静默丢弃，返回假成功
    return new Response(JSON.stringify({ ok: true }), {
      headers: { 'Content-Type': 'application/json' },
    });
  }

  // 2. 输入清洗
  const clean = (v: unknown): string =>
    String(v || '').replace(/[\x00-\x1F\x7F]/g, '').slice(0, 2000);

  const name = clean(data.get('name'));
  const email = clean(data.get('email'));
  const company = clean(data.get('company'));
  const country = clean(data.get('country'));
  const category = clean(data.get('category'));
  const quantity = clean(data.get('quantity'));
  const notes = clean(data.get('notes'));

  // 3. 必填验证
  if (!name || !email || !company || !notes) {
    return new Response(JSON.stringify({ ok: false, error: 'Missing required fields' }), {
      status: 400,
      headers: { 'Content-Type': 'application/json' },
    });
  }

  // 4. 邮箱正则验证
  const emailRe = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
  if (!emailRe.test(email)) {
    return new Response(JSON.stringify({ ok: false, error: 'Invalid email' }), {
      status: 400,
      headers: { 'Content-Type': 'application/json' },
    });
  }

  // 5. Resend API 发送（如果有 key）
  if (env.RESEND_API_KEY) {
    try {
      await fetch('https://api.resend.com/emails', {
        method: 'POST',
        headers: {
          'Authorization': `Bearer ${env.RESEND_API_KEY}`,
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          from: 'Luyi Crafts Website <inquiry@woodcraftsfactory.com>',
          to: [env.INQUIRY_TO || 'info@woodcraftsfactory.com'],
          reply_to: email,
          subject: `New Inquiry: ${category || 'General'} — ${company}`,
          html: `
            <h2>New Website Inquiry</h2>
            <p><strong>Name:</strong> ${name}</p>
            <p><strong>Email:</strong> ${email}</p>
            <p><strong>Company:</strong> ${company}</p>
            <p><strong>Country:</strong> ${country}</p>
            <p><strong>Category:</strong> ${category}</p>
            <p><strong>Quantity:</strong> ${quantity}</p>
            <p><strong>Notes:</strong><br>${notes.replace(/\n/g, '<br>')}</p>
          `,
        }),
      });
    } catch (e) {
      // 发送失败不阻塞，前端仍显示成功（日志留在 CF 控制台）
      console.error('Resend error:', e);
    }
  }

  return new Response(JSON.stringify({ ok: true }), {
    headers: { 'Content-Type': 'application/json' },
  });
};
