---
title: "Bài tập"
source: content/F5-computability/14-time/exercises.md
source_hash: "c8098c1c"
translator: agent
reviewed_by: ""
---

::: exercise exr:pnp-successor {level=1}
Hãy tìm số bước trung bình của Succ trên $2^n$ từ có độ dài $n \ge 1$, và so sánh nó với $t_{\mathrm{Succ}}(n)$.
:::

::: exercise exr:pnp-polynomial {level=1}
Hãy chứng minh rằng $\mathrm{TIME}(t_1) \subseteq \mathrm{TIME}(t_2)$ khi $t_1 = O(t_2)$, và rằng P đóng với phép hợp, phép giao và phép lấy phần bù.
:::

::: exercise exr:pnp-bh {level=1}
Từ $\langle \mathrm{Pal} \rangle \# 0110 \# 1^{10}$ có thuộc $\mathrm{BH}$ không? Nó có thuộc $\mathrm{BH}$ không nếu dùng $1^{16}$ thay cho $1^{10}$?
:::

::: exercise exr:pnp-pal-two-tapes {level=2}
Hãy viết bảng của một máy hai băng hoạt động như Pal2 của @sec:turm-variants, và chứng minh rằng nó mất $3n + 4$ bước trên mọi từ có độ dài $n$.
:::

::: exercise exr:pnp-simulation {level=2}
Hãy tính giá trị của cận @eq:turm-square-bound cho Pal2 trên $0^{64}$, với $t = 3n + 4$ và $k = 2$, và so sánh nó với $26\,467$ bước của phép mô phỏng.
:::

::: exercise exr:pnp-np-sigma {level=2}
Hãy chứng minh rằng NP đóng với phép hợp và phép giao, và rằng $A \in \mathrm{NP}$ khi $A \le_p B$ và $B \in \mathrm{NP}$.
:::

::: exercise exr:pnp-two-step {level=2}
Hãy đếm các mệnh đề tuyển của bảng của Parity với $u = 1$, $m = 0$ và $T = 2$ theo @eq:pnp-tableau-count. Công thức đó có thỏa được không?
:::

::: exercise exr:pnp-unit-add {level=2}
Cho $P$ là một chương trình thanh ghi không có $\mathrm{mul}$, chạy với chi phí đơn vị $U$ trên các đầu vào có độ dài nhị phân $n$. Hãy chứng minh rằng chi phí lôgarit của nó không vượt quá $U(1 + 3(n + U))$.
:::

::: exercise exr:pnp-bh-exp {level=2}
Hãy chứng minh rằng $\mathrm{BH}_2$ được quyết định trong thời gian $2^{O(m)}$, với $m$ là độ dài của đầu vào.
:::

::: exercise exr:pnp-multitape-general {level=2}
Hãy chứng minh rằng máy một băng của @thm:turm-multitape mất không quá $(4k + 23) t^2$ bước trước bước dọn dẹp khi $1 \le n \le t$. Điều gì xảy ra khi $t < n$?
:::

::: exercise exr:pnp-register-div {level=3}
Hãy thêm lệnh $\mathrm{div}(i, j, k)$, lệnh này đặt $R_i = \lfloor R_j / R_k \rfloor$ với $R_k > 0$. Hãy mở rộng phần 1 của @thm:pnp-register-cost bằng phép chia đặt tính.
:::

::: exercise exr:pnp-two-way-tableau {level=3}
Hãy viết trực tiếp bảng bị chặn cho một máy có băng hai chiều, với các ô $-T, \dots, T$. Bảng đó có bao nhiêu mệnh đề tuyển?
:::

::: exercise exr:pnp-conp {level=3}
Hãy chứng minh rằng $\mathrm{NP} = \mathrm{coNP}$ nếu có một tập NP-đầy đủ nào đó thuộc coNP.
:::

::: exercise exr:pnp-bh-np-complete {level=3}
Gọi $\mathrm{BH}_N$ là tập các từ $\langle M \rangle \# x \# 1^t$ sao cho $M$ dừng trên $x \# y$ trong vòng $t$ bước với một $y$ nào đó có $|y| = t$. Hãy chứng minh rằng $\mathrm{BH}_N$ là NP-đầy đủ.
:::

::: exercise exr:pnp-cook1971 {level=4 source=cook1971}
Cook đã chứng minh rằng việc nhận biết các công thức hằng đúng ở dạng chuẩn tuyển cũng khó như bài toán thỏa được, trước cả khi coNP được đặt tên. Hãy chứng minh từ @thm:ckl-cook-levin rằng các công thức hằng đúng này tạo thành một tập coNP-đầy đủ.
:::

::: exercise exr:pnp-baker1975 {level=4 source=baker1975}
Hãy thực hiện chi tiết cách dựng $B$ trong @sec:pnp-relativize. Hãy nói chính xác các máy truy vấn những từ nào, và chứng minh rằng $L_B \notin \mathrm{P}^B$.
:::

::: exercise exr:pnp-compute {level=2 compute=true}
Hãy dùng gói Go `examples/F5/time`.

1. Hãy dựng bảng của Parity cho mỗi từ có độ dài $4$ với $T = 5$, rồi giải nó. Có bao nhiêu bảng thỏa được?
2. Hãy in số mệnh đề tuyển của Parity với $m = 4$ ô tự do cho $T = 5, \dots, 10$, và so sánh với @eq:pnp-tableau-count. Tỉ số $N / (T + 1)^2$ tiến tới đâu?
:::

::: exercise exr:pnp-lean {level=2 lean=true}
Trong Mathlib, hãy chứng minh rằng hàm đồng nhất trên `Bool` tính được trong thời gian đa thức bằng `Turing.idComputableInPolyTime`, và rằng cận thời gian của nó là đa thức hằng $1$.
:::

::: lean exr:pnp-lean
:::
