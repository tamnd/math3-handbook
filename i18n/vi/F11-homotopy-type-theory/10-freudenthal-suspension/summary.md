---
title: "Tóm tắt"
source: content/F11-homotopy-type-theory/10-freudenthal-suspension/summary.md
source_hash: "f65a93e8"
translator: agent
reviewed_by: ""
---

- Với một kiểu có điểm gốc $(X, x_0)$, ánh xạ đơn vị của phép treo $\sigma : X \to \Omega(\Sigma X, \mathrm{N})$ đưa $x$ tới $m_x \bullet m_{x_0}^{-1}$. Đường $\sigma_0 : \sigma(x_0) = \mathrm{refl}$ là luật nghịch đảo, chứ không phải một phán đoán (@def:freu-unit).
- Tính liên thông của tổng nêm: cho $A$ là $n$-liên thông và $B$ là $m$-liên thông, với $n, m \ge 0$. Lấy một họ các $(n + m)$-kiểu trên $A \times B$, và một lát cắt của họ đó trên hai trục cùng với một đường tại góc. Lát cắt này mở rộng được ra toàn bộ tích (@thm:freu-wedge-connectivity). Không thể nâng cận $n + m$ lên một đơn vị (@exr:freu-false-bound).
- Các mã $\mathrm{Code}_{\mathrm{N}}(u) := \lVert \mathrm{fib}_\sigma(u) \rVert_{2n}$ và $\mathrm{Code}_{\mathrm{S}}(q) := \lVert \mathrm{fib}_{\mathrm{merid}}(q) \rVert_{2n}$ khớp lại thành một họ trên $\Sigma X$. Giá trị của họ này ở phía trên mỗi kinh tuyến là một họ các tương đương, được dựng từ bổ đề liên thông của tổng nêm, và tính đơn trị biến chúng thành các đường (@lem:freu-codes).
- Định lý treo Freudenthal: nếu $X$ là $n$-liên thông với $n \ge 0$ thì $\sigma$ và $\mathrm{merid}$ là $2n$-liên thông (@thm:freu-freudenthal). Chứng minh tìm một tâm trong mỗi kiểu mã bằng phép vận chuyển, rồi co rút nó bằng quy nạp trên phép chặt cụt và quy nạp đường.
- Vậy $\pi_k(X) \to \pi_{k+1}(\Sigma X)$ là một song ánh với $0 \le k \le 2n$, là một đẳng cấu nhóm với $1 \le k \le 2n$, và là toàn ánh với $k = 2n + 1$ (@cor:freu-suspension-groups).
- Với các mặt cầu, $\pi_k(S^n) \cong \pi_{k+1}(S^{n+1})$ với $1 \le k \le 2n - 2$, và $\pi_n(S^n) \cong \mathbb{Z}$ với mọi $n \ge 1$ (@thm:freu-spheres). Ngoài ra, $\pi_3(S^2) \cong \mathbb{Z}$, mặt cầu $S^n$ không phải là $n$-liên thông, và $S^m \simeq S^n$ chỉ khi $m = n$ (@cor:freu-dimension).
- Các chỗ với $k \le 2n - 2$ tạo thành miền ổn định, và thân $s$ ổn định từ $n = s + 2$ trở đi. Các nhóm khác trong bảng là các kết quả được trích dẫn về các không gian. Brunerie tính $\pi_4(S^3) \cong \mathbb{Z}/2$ trong lý thuyết kiểu, và Blakers và Massey cho một định lý tổng quát hơn (@sec:freu-known).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\iota_p$, $\iota'_p$ | các luật nghịch đảo $p \bullet p^{-1} = \mathrm{refl}$ và $p^{-1} \bullet p = \mathrm{refl}$ | @sec:freu-statement |
| $m_x$ | kinh tuyến $\mathrm{merid}(x) : \mathrm{N} = \mathrm{S}$ | @sec:freu-statement |
| $\sigma$ | ánh xạ đơn vị của phép treo $X \to \Omega(\Sigma X, \mathrm{N})$, $x \mapsto m_x \bullet m_{x_0}^{-1}$ | @sec:freu-statement |
| $\sigma_0$ | đường $\iota_{m_{x_0}} : \sigma(x_0) = \mathrm{refl}$ | @sec:freu-statement |
| $\mathrm{Code}_{\mathrm{N}}(u)$ | kiểu $\lVert \mathrm{fib}_\sigma(u) \rVert_{2n}$ với $u : \mathrm{N} = \mathrm{N}$ | @sec:freu-codes |
| $\mathrm{Code}_{\mathrm{S}}(q)$ | kiểu $\lVert \mathrm{fib}_{\mathrm{merid}}(q) \rVert_{2n}$ với $q : \mathrm{N} = \mathrm{S}$ | @sec:freu-codes |
| $\mathrm{Code}$ | họ trên $\Sigma X$ với các giá trị $\mathrm{Code}_{\mathrm{N}}$ và $\mathrm{Code}_{\mathrm{S}}$ | @sec:freu-codes |
| $E_{x_1, u}$ | tương đương $\mathrm{Code}_{\mathrm{N}}(u) \simeq \mathrm{Code}_{\mathrm{S}}(u \bullet m_{x_1})$ | @sec:freu-codes |
| $\pi^{\mathrm{s}}_s$ | thân ổn định $s$, nhóm $\pi_{n+s}(S^n)$ với $n \ge s + 2$ | @sec:freu-known |
