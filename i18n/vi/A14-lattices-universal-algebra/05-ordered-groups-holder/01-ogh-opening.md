---
title: "Hai bản sao của ℤ"
source: content/A14-lattices-universal-algebra/05-ordered-groups-holder/01-ogh-opening.md
source_hash: "32772e50"
translator: agent
reviewed_by: ""
---

Sắp thứ tự các cặp số nguyên như các từ trong một cuốn từ điển. Đặt $(a, b) < (c, d)$ khi $a < c$, hoặc khi $a = c$ và $b < d$. Đây là thứ tự từ điển trên $\mathbb{Z} \times \mathbb{Z}$. Nó là một thứ tự toàn phần. Phép cộng cũng bảo toàn nó: nếu $(a, b) < (c, d)$, thì $(a + s, b + t) < (c + s, d + t)$ với mỗi $(s, t)$, vì cùng một trường hợp của định nghĩa vẫn đúng.

Các số nguyên và các số thực là các nhóm có một thứ tự toàn phần được phép cộng bảo toàn. Nhóm $\mathbb{Z} \times \mathbb{Z}$ với thứ tự này có nằm trong $\mathbb{R}$ không? Nói chính xác, có một đồng cấu đơn ánh $f \colon \mathbb{Z} \times \mathbb{Z} \to \mathbb{R}$ thỏa mãn $f(u) \le f(v)$ mỗi khi $u \le v$ không?

Không có đồng cấu nào như thế. Giả sử $f$ là một ánh xạ như thế. Vì $(0, 0) < (0, 1)$, ta được $0 = f(0, 0) \le f(0, 1)$, và $f(0, 1) \ne 0$ vì $f$ là đơn ánh. Vậy $s = f(0, 1) > 0$. Với mỗi $n \ge 1$ ta có $(0, n) < (1, 0)$, nên
$$ n s = f(0, n) \le f(1, 0) . $$ {#eq:ogh-opening}
Điều này đúng với mọi $n$, và điều đó mâu thuẫn với tính chất Archimedes của $\mathbb{R}$ (@thm:reals-archimedean). @fig:ogh-opening cho thấy vật cản: phần tử $(0, 1)$ nhỏ vô hạn so với $(1, 0)$.

Định lý Hölder nói rằng vật cản này là vật cản duy nhất (@thm:ogh-holder). Các Mục 2 đến 4 xây dựng ngôn ngữ, và Mục 5 chứng minh định lý. Các Mục 6 đến 8 xét các nhóm con lồi, các nhóm abel có một thứ tự, và các trường sắp thứ tự.

::: check chk:ogh-opening

1. Với thứ tự từ điển, hãy liệt kê các cặp $(a, b)$ thỏa mãn $(0, 0) < (a, b) < (1, 0)$.
2. Sắp thứ tự $\mathbb{Z} \times \mathbb{Z}$ bằng cách đặt $(a, b) < (c, d)$ khi $b < d$, hoặc $b = d$ và $a < c$. Bây giờ phần tử nào nhỏ vô hạn so với phần tử nào?
:::
