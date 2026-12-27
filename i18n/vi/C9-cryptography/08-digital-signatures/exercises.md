---
title: "Bài tập"
source: content/C9-cryptography/08-digital-signatures/exercises.md
source_hash: "e27b7d7b"
translator: agent
reviewed_by: ""
---

::: exercise exr:dsig-rsa-running {level=1}
Dùng RSA sách giáo khoa với khóa mẫu $N = 1032247$, $e = 3$ và $d = 171703$. Kẻ tấn công chỉ được hỏi chữ ký trên $2$ và $3$, và nhận được $\sigma_2 = 147521$ và $\sigma_3 = 377886$.

1. Từ hai chữ ký này, tính các chữ ký trên $6$, $12$ và $18$, rồi kiểm tra một trong các chữ ký đó bằng khóa công khai.
2. Tìm chữ ký trên $8$ và trên $1000$ mà không dùng truy vấn nào và không dùng lũy thừa nào với số mũ $d$. Những thông điệp nào nhỏ hơn $N$ có một chữ ký mà ai cũng viết ra được ngay?
:::

::: exercise exr:dsig-lamport-three {level=1}
Lấy các khóa của @ex:dsig-lamport-three, với $f(x) = 4^x \bmod 2039$.

1. Viết ra chữ ký trên $110$.
2. Kiểm tra giá trị cuối cùng của chữ ký đó bằng khóa công khai: tính $4^{130} \bmod 2039$ bằng phép bình phương lặp, và liệt kê các bình phương mà bạn dùng.
:::

::: exercise exr:dsig-check-692 {level=1}
Trong @ex:dsig-two-runs, bên chứng minh trả lời câu thách đấu $5$ bằng $692$. Hãy kiểm tra bằng tay rằng $4^{692} \equiv 360 \cdot 572^5 \pmod{2039}$. Viết $692$ trong cơ số 2, tính $4^{2^i} \bmod 2039$ với $i \le 9$, và nhân các bình phương mà các bit chọn. Sau đó tính $572^5$ từ $572^2$ và $572^4$.
:::

::: exercise exr:dsig-lamport-two {level=2}
Giả sử một khóa của lược đồ Lamport ký hai thông điệp $m \ne m'$ gồm $\ell$ bit, và gọi $D$ là tập các vị trí mà hai thông điệp khác nhau.

1. Chỉ ra rằng từ hai chữ ký, ai cũng tính được một chữ ký hợp lệ trên mọi thông điệp $m''$ với $m''_i = m_i$ khi $i \notin D$. Ngoài $m$ và $m'$, có bao nhiêu thông điệp như vậy?
2. Suy ra rằng có một chữ ký giả mạo khi $|D| \ge 2$, và rằng cách này không cho chữ ký giả mạo nào khi $|D| = 1$.
3. Nêu một kẻ tấn công dùng hai truy vấn và thắng trò chơi của @def:dsig-unforgeable với xác suất 1 cho mọi $\ell \ge 2$.
4. Với các khóa của @ex:dsig-lamport-three và các chữ ký trên $101$ và $010$, hãy ký $111$.
:::

::: exercise exr:dsig-winternitz {level=2}
Dùng các ký hiệu của @alg:dsig-winternitz.

1. Chỉ ra rằng tổng kiểm tra $C$ thỏa mãn $0 \le C \le L_1 (w - 1) < w^{L_2}$, nên $L_2$ chữ số đủ để viết $C$.
2. Chứng minh @prop:dsig-winternitz.
3. Giả sử thay vào đó tổng kiểm tra là $C' = \sum_{i=1}^{L_1} a_i$. Nêu hai vectơ chữ số $a \ne a'$ sao cho $v(a')_i \ge v(a)_i$ với mọi $i$.
:::

::: exercise exr:dsig-textbook-rsa {level=2}
Chứng minh @prop:dsig-textbook-rsa. Trong phần 2, hãy chỉ ra cách kẻ tấn công tìm $m_1$ và $m_2$ cho một thông điệp mục tiêu $m$ khi $m$ là một phần tử khả nghịch theo môđun $N$, và nói cách xử lý trường hợp $m$ không khả nghịch.
:::

::: exercise exr:dsig-linear-nonces {level=2}
Một người ký các chữ ký Schnorr chọn số dùng một lần đầu tiên $k_1$ một cách đúng đắn, nhưng sau đó lấy $k_2 = a k_1 + b \bmod q$ với các hằng số công khai $a$ và $b$.

1. Gọi $(R_1, s_1)$ và $(R_2, s_2)$ là hai chữ ký, với các câu thách đấu $e_1$ và $e_2$. Chỉ ra rằng $x = (s_2 - a s_1 - b)(e_2 - a e_1)^{-1} \bmod q$ khi $e_2 \ne a e_1$ trong $\mathbb{Z}/q\mathbb{Z}$.
2. Trong nhóm mẫu, $x$ chưa biết, $k_1 = 77$, $a = 2$ và $b = 1$. Hai câu thách đấu là $e_1 = 5$ và $e_2 = 9$, và các câu trả lời là $s_1 = 692$ và $s_2 = 243$. Tìm $x$. Kiểm tra rằng $R_2 = 4^{155} \bmod 2039 = 494$ khớp.
3. Làm tương tự cho ECDSA: hai chữ ký $(r_1, s_1)$ trên $h_1$ và $(r_2, s_2)$ trên $h_2$ với $k_2 = a k_1 + b$. Viết khóa $d$ dưới dạng một thương, và nói khi nào thương đó tồn tại.
:::

::: exercise exr:dsig-aggregate {level=2}
Chứng minh @prop:dsig-aggregate. Sau đó, cho $\sigma_1, \sigma_2$ là các chữ ký hợp lệ trên $m_1, m_2$ dưới $pk_1, pk_2$, và cho $u \ne 1$ là một phần tử của $\mathbb{G}$. Chỉ ra rằng cặp $(\sigma_1 u, \sigma_2 u^{-1})$ có cùng chữ ký gộp, mặc dù cả hai phần của cặp này đều không phải là chữ ký hợp lệ. Một chữ ký gộp chứng minh điều gì, và không chứng minh điều gì?
:::

::: exercise exr:dsig-hash-collision {level=2}
1. Trong @thm:dsig-hash-and-sign, giả sử một kẻ tấn công biết hai thông điệp $m \ne m'$ với $H^s(m) = H^s(m')$. Nêu một kẻ tấn công chống lại $\Pi'$ dùng một truy vấn và thắng với xác suất 1. Vậy không thể bỏ số hạng cho các va chạm trong @eq:dsig-hash-and-sign.
2. Hàm băm đồ chơi của @ex:dsig-bls-toy có các giá trị $h(m) \in \{0, \ldots, 16\}$. Giải thích vì sao trong 18 thông điệp tùy ý luôn có hai thông điệp có cùng một chữ ký dưới mọi khóa. Vì sao điều này không mâu thuẫn với @thm:dsig-bls?
:::

::: exercise exr:dsig-message-nonce {level=2}
Một người ký các chữ ký Schnorr không có nguồn bit ngẫu nhiên. Người ký lấy số dùng một lần $k = G(m)$, trong đó $G$ là một hàm băm công khai vào $\mathbb{Z}/q\mathbb{Z}$.

1. Chỉ ra rằng ai cũng khôi phục được $x$ từ một chữ ký $(R, s)$ trên một thông điệp $m$ với $e = H(R, m) \ne 0$.
2. Trong nhóm mẫu, $G(m) = 77$, $e = 5$ và $s = 692$. Tìm $x$.
3. Giả thiết nào của @prop:dsig-deterministic không thỏa mãn ở đây?
:::

::: exercise exr:dsig-stateless {level=3}
Một lược đồ cây như trong @thm:dsig-merkle-many có $N = 2^h$ khóa dùng một lần và không có bộ đếm. Với mỗi chữ ký, lược đồ chọn một lá theo phân phối đều và độc lập với các lần chọn trước. Gọi $p(n)$ là xác suất để $n$ chữ ký dùng một lá nào đó hai lần.

1. Chỉ ra rằng $p(n) \le n(n-1)/(2N)$.
2. Chỉ ra rằng $p(n) \ge 1 - \exp(-n(n-1)/(2N))$. Dùng $1 - t \le e^{-t}$.
3. Với $h = 20$, một chương trình tìm ra rằng 1206 là số chữ ký nhỏ nhất cho $p(n) \ge 1/2$. So sánh với hai cận. Các cận cho biết gì về bậc độ lớn của số này?
4. Độ an toàn ra sao khi một lá gồm các khóa Lamport được dùng hai lần (@exr:dsig-lamport-two)? Số $h$ phải lớn đến mức nào để cận của phần 1 cho $p(2^{30}) \le 2^{-30}$?
:::

::: exercise exr:dsig-forking-one {level=3}
Chứng minh trực tiếp @lem:dsig-forking cho $Q = 1$: chỉ ra rằng $\mathrm{frk} \ge \mathrm{acc} (\mathrm{acc} - 1/h)$. Sau đó, cho $S \subseteq \mathcal{C}$ có $\varepsilon h$ phần tử, và giả sử $\mathcal{A}$ đưa ra $J = 1$ nếu $h_1 \in S$ và $J = 0$ trong trường hợp ngược lại. Chỉ ra rằng với $\mathcal{A}$ này, dấu bằng xảy ra trong cận.
:::

::: exercise exr:dsig-listener {level=3}
Chứng minh rằng giao thức của Schnorr với $h \le q$ an toàn trước một kẻ nghe lén khi lôgarit rời rạc trong nhóm là khó. Chính xác hơn: giả sử $\mathcal{A}$ thấy $n$ bản ghi rồi vượt qua phép kiểm tra với xác suất $\varepsilon$. Hãy dựng một thuật toán $\mathcal{B}$ có thời gian khoảng hai lần thời gian của $\mathcal{A}$ và tìm được $x$ từ $y$ với xác suất ít nhất là $\varepsilon (\varepsilon - 1/h)$. Sau đó chỉ ra rằng nếu $1/h$ không đáng kể và $\varepsilon$ không phải là không đáng kể thì $\varepsilon(\varepsilon - 1/h)$ không phải là không đáng kể.
:::

::: exercise exr:dsig-rogue-key {level=3}
1. Trong nhóm của @ex:dsig-bls-toy, đặt $pk_A = 3P_0 = (672, 683)$. Kẻ tấn công lấy $t = 5$. Tính khóa gian lận $pk_E = tP_0 - pk_A$ của kẻ tấn công dưới dạng một bội của $P_0$, và chữ ký gộp giả trên thông điệp $\texttt{buy}$, với $h(\texttt{buy}) = 7$. Kiểm tra @eq:dsig-aggregate bằng các lũy thừa của $z = \hat e(P_0, P_0)$. Một chương trình cho $2P_0 = (48, 155)$.
2. Bây giờ mọi khóa phải đi kèm một bằng chứng sở hữu khóa $\pi = H'(pk)^x$, được kiểm tra bằng $\hat e(\pi, g) = \hat e(H'(pk), pk)$, trong đó $H'$ là một hàm băm thứ hai vào $\mathbb{G}$. Giả sử $E$ công bố $pk_E = g^t pk_A^{-1}$ với một bằng chứng hợp lệ $\pi_E$. Chỉ ra rằng khi đó $E$ tính được một chữ ký BLS của $A$, với hàm băm $H'$, trên thông điệp $pk_E$. Nếu $pk_E \ne pk_A$, vì sao đây là một chữ ký giả mạo theo nghĩa của @def:dsig-unforgeable? Khi $pk_E = pk_A$ thì $E$ biết gì?
3. Vì sao $H'$ phải khác hàm băm $H$ của các thông điệp? Tìm một tấn công khi $H' = H$ và một người ký ký các thông điệp do người khác chọn.
:::

::: exercise exr:dsig-fdh-coron {level=4 source=coron2000}
Hãy cải thiện phần mất mát của @thm:dsig-fdh như Coron đã làm. Cố định $\rho \in [0, 1)$. Thuật toán $\mathcal{B}$ nhận $(N, e, y)$ và chạy $\mathcal{A}'$ của chứng minh của @thm:dsig-fdh. Với mỗi truy vấn băm $m_i$, thuật toán lấy một phần tử khả nghịch $r_i$ phân phối đều và một đồng xu $c_i$ với $\Pr[c_i = 1] = \rho$. Thuật toán trả lời $r_i^e$ nếu $c_i = 1$ và $y \, r_i^e$ nếu $c_i = 0$.

1. Chỉ ra rằng mọi giá trị băm là các phần tử khả nghịch độc lập và phân phối đều, và các đồng xu độc lập với những gì $\mathcal{A}'$ thấy cho đến lúc $\mathcal{B}$ dừng.
2. Nói cách $\mathcal{B}$ trả lời các truy vấn ký, khi nào $\mathcal{B}$ dừng, và cách $\mathcal{B}$ tìm một căn của $y$ từ một chữ ký giả mạo trên một thông điệp với $c_i = 0$.
3. Chỉ ra rằng $\mathcal{B}$ thành công với xác suất ít nhất là $\rho^{q_S} (1 - \rho) \Pr_{G_1}[\mathcal{A}' \text{ thắng}]$.
4. Chỉ ra rằng $\rho = q_S/(q_S + 1)$ cho $\rho^{q_S}(1 - \rho) \ge 1/(\mathrm{e}(q_S + 1))$, trong đó $\mathrm{e}$ là cơ số của lôgarit tự nhiên. Suy ra rằng
$$ \mathrm{Adv}_{\mathrm{FDH}}(\mathcal{A}) \le \mathrm{e}\,(q_S + 1) \, \mathrm{Adv}_{\mathrm{RSA}}(\mathcal{B}) + \frac{Q\,(p + q - 1)}{N} , $$
nên phần mất mát nhỏ hơn $3(q_S + 1)$ và không còn phụ thuộc vào $q_H$.
:::

::: exercise exr:dsig-forking-general {level=4 source=bellareneven2006}
Bellare và Neven phát biểu @lem:dsig-forking cho mọi thuật toán nhận một danh sách các giá trị ngẫu nhiên. Bài tập này chỉ ra rằng cận đó gần với giá trị thật.

1. Giả sử thuật toán rẽ nhánh chỉ chọn một giá trị mới cho $h'_J$ và giữ nguyên $h_{J+1}, \ldots, h_Q$ trong lần chạy thứ hai. Chỉ ra rằng @eq:dsig-forking vẫn đúng.
2. Cho $S \subseteq \mathcal{C}$ có $p h$ phần tử với $0 < p < 1$. Giả sử $\mathcal{A}$ đưa ra chỉ số $j$ đầu tiên với $h_j \in S$ làm $J$, và $J = 0$ nếu không có chỉ số nào như vậy. Chỉ ra rằng $\mathrm{acc} = 1 - (1 - p)^Q$ và $\mathrm{frk} = \mathrm{acc}\,(p - 1/h)$ với thuật toán rẽ nhánh của Mục 8.5.
3. Chỉ ra rằng $\mathrm{acc} \ge Q p \,(1 - (Q - 1)p/2)$. Suy ra rằng khi $Q p \le 1/5$, thuật toán $\mathcal{A}$ này có $\mathrm{frk} \le \mathrm{acc}^2 / (0.9\, Q)$. Vậy không thể thay hệ số $1/Q$ trong @eq:dsig-forking bằng một hệ số lớn hơn $1/Q$ nhiều.
:::

::: exercise exr:dsig-compute {level=2 compute=true}
Dùng gói `signatures`.

1. Khôi phục $x$ từ hai lần chạy $(5, 692)$ và $(9, 165)$ của @ex:dsig-two-runs bằng `Running.Extract`.
2. Trong @ex:dsig-ecdsa-nonce, người ký dùng một số dùng một lần cho $(r, s_1) = (252, 32)$ trên $h_1 = 100$ và cho $(r, s_2) = (252, 505)$ trên $h_2 = 200$, trên đường cong có $1021$ điểm. Khôi phục $k$ và $d$ bằng `math/big`. Chỉ ra rằng `Extract`, khi được gọi trên một `Group` có `Q` bằng 1021 và với vai trò của các giá trị băm và các câu trả lời được đổi chỗ cho nhau, cho ra $k$.
:::

::: exercise exr:dsig-lean {level=2 lean=true}
Chứng minh @eq:dsig-extract trong Lean: hai câu trả lời với cùng một số dùng một lần cho ra khóa. Tactic `field_simp` khử mẫu số khi nó biết rằng $e - e' \ne 0$.

```lean
example (p : ℕ) [Fact p.Prime] (k x e e' s s' : ZMod p)
    (hs : s = k + e * x) (hs' : s' = k + e' * x) (he : e ≠ e') :
    x = (s - s') / (e - e') := by
  sorry
```
:::
