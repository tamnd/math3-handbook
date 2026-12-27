---
title: "Bài tập"
source: content/C9-cryptography/02-pseudorandomness/exercises.md
source_hash: "fd09af30"
translator: agent
reviewed_by: ""
---

::: exercise exr:owfn-taps {level=1}
Một thanh ghi dịch có độ dài 4 cho các bit $10001111$, và các bit của nó thỏa mãn @eq:owfn-recurrence với $n = 4$ trên $\mathbb{F}_2$. Hãy tìm $c_0, c_1, c_2, c_3$ như trong @ex:owfn-register, và dự đoán bốn bit tiếp theo. Chu kỳ của dãy là bao nhiêu?
:::

::: exercise exr:owfn-integer-square {level=1}
Đọc một xâu $x$ gồm $\lambda$ bit như một số $0 \le x < 2^\lambda$, và cho $f(x)$ là dạng nhị phân của số nguyên $x^2$, không lấy theo môđun nào. Hãy cho một bộ nghịch đảo luôn thắng và cần nhiều nhất là $\lambda$ phép bình phương các số nhỏ hơn $2^\lambda$. Vì sao bộ nghịch đảo này thất bại với $x \mapsto x^2 \bmod N$?
:::

::: exercise exr:owfn-feistel-numbers {level=1}
Lấy các khối 8 bit, viết thành hai số từ 0 tới 15, với các hàm vòng $g_1(r) = 3r + 1$ và $g_2(r) = r^2 + 5$ modulo 16, áp dụng theo thứ tự này. Hãy mã hóa khối $(6, 11)$ với hai vòng, và giải mã kết quả bằng @eq:owfn-feistel-inverse. $g_2$ có phải là một song ánh của $\{0, \ldots, 15\}$ không?
:::

::: exercise exr:owfn-feistel {level=2}
Hãy chứng minh @prop:owfn-feistel. Sau đó chỉ ra rằng nghịch đảo của mạng $\Phi_{f_r} \circ \cdots \circ \Phi_{f_1}$ là $\tau\, \Phi_{f_1} \circ \cdots \circ \Phi_{f_r}\, \tau$: cùng một mạch với các hàm vòng theo thứ tự ngược lại, nằm giữa hai phép đổi chỗ.
:::

::: exercise exr:owfn-two-rounds {level=2}
Hãy chứng minh @prop:owfn-two-rounds. Với phần 2, hỏi hai truy vấn $(L, R)$ và $(L', R)$ với $L \ne L'$. Hãy đếm chính xác phép thử của bạn được thỏa mãn thường xuyên đến đâu với một hoán vị phân phối đều.
:::

::: exercise exr:owfn-switching {level=2}
Hãy chứng minh @lem:owfn-switching. Trả lời mỗi truy vấn bằng một xâu phân phối đều $y$. Trong thế giới của hoán vị, rút một xâu phân phối đều mới trong các giá trị chưa dùng khi $y$ đã là một câu trả lời. Hãy dùng @lem:secd-difference, và giải thích vì sao bạn có thể giả thiết rằng mọi truy vấn đều khác nhau.
:::

::: exercise exr:owfn-copy-bit {level=2}
Cho $G$ là một bộ sinh giả ngẫu nhiên an toàn với độ giãn $\ell$, và cho $G'(s) = G(s) \,\|\, w_1$, trong đó $w_1$ là bit đầu tiên của $w = G(s)$. Hãy cho một bộ phân biệt chống lại $G'$ với lợi thế $\frac12$. Tổng quát hơn, hãy chỉ ra rằng $G(s) \,\|\, \beta(G(s))$ không an toàn với mọi bit $\beta(w)$ được tính từ $w$ trong thời gian đa thức.
:::

::: exercise exr:owfn-generator-one-way {level=2}
Cho $G$ là một bộ sinh giả ngẫu nhiên an toàn với độ giãn $2\lambda$. Hãy chỉ ra rằng $G$, xem như một hàm từ $\lambda$ bit tới $2\lambda$ bit, là một hàm một chiều. Ở dạng chính xác: một bộ nghịch đảo $\mathcal{A}$ cho một bộ phân biệt $\mathcal{D}$ với $\mathrm{Adv}(\mathcal{D}) \ge \Pr[\mathcal{A} \text{ thắng}] - 2^{-\lambda}$.
:::

::: exercise exr:owfn-prefix {level=2}
Cho $G = G_0 \,\|\, G_1$ nhân đôi đầu vào của nó, và cho $F$ được định nghĩa bởi @alg:owfn-ggm trên mọi xâu $x$ với $1 \le \lvert x \rvert \le n$.

1. Hãy cho một kẻ tấn công với hai truy vấn có lợi thế ít nhất là $1 - 2^{-\lambda}$.
2. Chứng minh của @thm:owfn-ggm hỏng ở đâu với $F$ này?
3. Đặt $e(x) = x\,1\,0^{n - 1 - \lvert x \rvert}$ với $\lvert x \rvert \le n - 1$. Hãy chỉ ra rằng $e$ là đơn ánh, và $x \mapsto F_k(e(x))$, với $F$ trên các xâu có đúng $n$ bit, là giả ngẫu nhiên trên mọi xâu có ít hơn $n$ bit.
:::

::: exercise exr:owfn-affine {level=2}
Cho mỗi hàm vòng là affine trên $\mathbb{F}_2$: $f_i(R) = M_i R \oplus c_i$, với một ma trận $M_i$ gồm $n \times n$ bit và một xâu $c_i$.

1. Hãy chỉ ra rằng mọi mạng Feistel với các vòng như vậy, với số vòng bất kỳ, thỏa mãn $P(x \oplus y) = P(x) \oplus P(y) \oplus P(0)$ với mọi khối $x$ và $y$.
2. Hãy cho một kẻ tấn công với bốn truy vấn và lợi thế $1 - 1/(2^{2n} - 3)$ chống lại mọi mạng này.
3. Vì sao điều này không mâu thuẫn với @thm:owfn-luby-rackoff?
:::

::: exercise exr:owfn-stretch {level=3}
Hãy chứng minh @prop:owfn-stretch với các biến lai mà văn bản mô tả sau mệnh đề. Kiểm tra rằng $\mathcal{B}$ chạy $G$ nhiều nhất là $\ell - 1$ lần, và lợi thế của nó đúng bằng $\mathrm{Adv}(\mathcal{D})/\ell$.
:::

::: exercise exr:owfn-first-bit {level=3}
Cho $h$ và $g$ là các hàm một chiều.

1. Hãy chỉ ra rằng hàm $f(x_1, x_2) = (x_1, h(x_2))$ của @pit:owfn-hides là một chiều, và bit đầu tiên của đầu vào của nó không phải là lõi cứng.
2. Trên các đầu vào $(x, a)$ với $x \in \{0, 1\}^n$ và $a \in \{1, \ldots, n\}$, rút một cách đều, đặt $f(x, a) = (g(x), a, x_a)$. Hãy chỉ ra rằng $f$ là một chiều, và với mỗi $i$, một kẻ tấn công đoán $x_i$ từ $f(x, a)$ với lợi thế $1/(2n)$.
:::

::: exercise exr:owfn-inner-loop {level=3}
Cố định $x \in \{0, 1\}^n$, và cho một máy tiên tri trả lời đúng $\langle x, r \rangle$ với ít nhất 90 phần trăm các xâu $r$.

1. Với một $r$ phân phối đều, hãy chỉ ra rằng phép xor của các câu trả lời cho $r$ và cho $r \oplus e_i$ là $x_i$ với xác suất ít nhất là $0.8$.
2. Với mỗi $i$, lấy $k$ xâu $r$ độc lập và bỏ phiếu theo đa số trên $k$ phép xor. Hãy dùng @thm:secd-amplify để tìm một $k$ sao cho cả $n$ bit đều đúng với xác suất ít nhất là $0.9$. Tính $k$ và số câu hỏi với $n = 128$.
3. Vì sao cùng vòng lặp này thất bại với một máy tiên tri chỉ đúng với $\frac12 + \varepsilon$ các xâu, với $\varepsilon \le \frac14$?
:::

::: exercise exr:owfn-three-rounds {level=3}
Cho $E$ là một mạng Feistel ba vòng trên các khối $2n$ bit, với các hàm vòng bất kỳ.

1. Hỏi $(L_1, R)$ và $(L_2, R)$ với $L_1 \ne L_2$, với các câu trả lời $(Y_1, Z_1)$ và $(Y_2, Z_2)$. Sau đó hỏi truy vấn ngược $(Y_2, Z_2 \oplus L_1 \oplus L_2)$. Hãy chỉ ra rằng nửa phải của câu trả lời là $R \oplus Y_1 \oplus Y_2$.
2. Hãy chỉ ra rằng một hoán vị phân phối đều vượt qua phép thử này với xác suất không quá $3 \cdot 2^{-n}$. Vậy ba vòng không phải là một hoán vị giả ngẫu nhiên mạnh.
3. Với bốn vòng, câu trả lời là $(Z, Y \oplus f_4(Z))$. Hãy giải thích vì sao phép tấn công thất bại ở đó.
:::

::: exercise exr:owfn-discrete-log {level=4 source=blummicali1984}
Cho $p$ là một số nguyên tố lẻ có một căn nguyên thủy $g$, và viết mỗi phần tử khả nghịch dưới dạng $y = g^x$ với $0 \le x \le p - 2$. Đặt $h(x) = 1$ nếu $x \ge (p - 1)/2$ và $h(x) = 0$ trong trường hợp ngược lại. Blum và Micali chứng minh rằng $h$ là một bit lõi cứng của $x \mapsto g^x \bmod p$ nếu lôgarit rời rạc là khó [@blummicali1984].

1. Hãy chỉ ra rằng bit cuối của $x$ dễ tìm từ $y$, bằng @thm:qres-euler-criterion.
2. Cho $y = g^{2t}$ với $0 \le t < (p - 1)/2$. Hãy chỉ ra rằng hai căn bậc hai của $y$ là $g^t$ và $g^{t + (p - 1)/2}$, và $h$ phân biệt được chúng.
3. Cho một máy tiên tri tính $h(x)$ từ $y$ không có lỗi. Hãy tìm toàn bộ $x$ với khoảng $\log_2 p$ câu hỏi, các căn bậc hai theo @alg:qres-sqrt và phần 1.
4. Cho máy tiên tri chỉ đúng với $\frac12 + \varepsilon$ các phần tử khả nghịch. Hãy giải thích vì sao các câu hỏi $y g^{c}$ với $c$ ngẫu nhiên có ích, và khó khăn nào còn lại.
:::

::: exercise exr:owfn-weak-strong {level=4 source=goldreich2001}
Hãy chứng minh @prop:owfn-weak-strong, như trong [@goldreich2001, Mục 2.3]. Cho $\mathcal{A}$ nghịch đảo $g$ với xác suất $\delta \ge 1/q(\lambda)$ với vô số $\lambda$. Gọi $x$ là tốt nếu, tại một vị trí $i$ nào đó, bộ có $f(x)$ ở vị trí $i$ và $f$ của các xâu phân phối đều ở những vị trí khác được nghịch đảo với xác suất ít nhất là $1/(2t\,q(\lambda))$.

1. Hãy cho một bộ nghịch đảo cho $f$ thành công trên mỗi $x$ tốt với xác suất ít nhất là $1 - e^{-\lambda}$.
2. Hãy chỉ ra rằng các xâu tốt có xác suất ít nhất là $1 - 1/(2p(\lambda))$ với các $\lambda$ này, khi $\lambda$ lớn. Chặn $\Pr[\mathcal{A} \text{ thắng}]$ bằng hai trường hợp: một $x_i$ nào đó là xấu, và tất cả đều tốt.
3. Hãy kết luận rằng $g$ là một chiều.
:::

::: exercise exr:owfn-compute {level=2 compute=true}
Các hàm `BBS`, `StatePeriod` và `BitPeriod` của gói `prng` tính bộ sinh của @alg:owfn-bbs và các chu kỳ của nó. Lấy $N = 1050589$.

1. Hãy tìm chu kỳ của các trạng thái và của các bit với hạt giống 2024, và đếm số bit 1 trong một chu kỳ.
2. Chạy `StatePeriod` với mỗi hạt giống từ 2 tới 1000. Những chu kỳ nào xuất hiện, và thường xuyên đến đâu?
3. Hãy giải thích các chu kỳ bằng các cấp của @ex:owfn-bbs. Vì sao không có hạt giống nào cho chu kỳ trên 25908?
:::

::: exercise exr:owfn-lean {level=2 lean=true}
Viết một nửa khối như một hàm `Fin n → Bool` và phép xor như `xor` tại mỗi vị trí. Vòng của @eq:owfn-feistel là phép đổi chỗ hai nửa sau ánh xạ $(L, R) \mapsto (L \oplus f(R), R)$. Hãy chứng minh trong Lean rằng ánh xạ này là một phép đối hợp, và vòng là một song ánh. Mathlib có `Bool.xor_self`, `Function.Involutive.bijective` và `Prod.swap_bijective`.

```lean
example {n : ℕ} (f : (Fin n → Bool) → (Fin n → Bool)) :
    Function.Involutive (fun p : (Fin n → Bool) × (Fin n → Bool) =>
      ((fun i => xor (p.1 i) (f p.2 i)), p.2)) := by
  sorry

example {n : ℕ} (f : (Fin n → Bool) → (Fin n → Bool)) :
    Function.Bijective (fun p : (Fin n → Bool) × (Fin n → Bool) =>
      (p.2, (fun i => xor (p.1 i) (f p.2 i)))) := by
  sorry
```
:::
