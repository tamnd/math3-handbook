---
title: "Bài tập"
source: content/C9-cryptography/01-security-definitions/exercises.md
source_hash: "51018a41"
translator: agent
reviewed_by: ""
---

::: exercise exr:secd-shift {level=1}
Bản mã TLLATLHAAOLNHALHAUVVU là của một văn bản tiếng Anh dưới một hệ mã dịch chuyển. Các chữ L và A đều xuất hiện năm lần, và không chữ cái nào khác xuất hiện nhiều hơn. Hãy thử hai phép dịch đưa chữ E tới L hoặc tới A, và tìm khóa cùng văn bản.
:::

::: exercise exr:secd-two-time {level=1}
Alice dùng đệm dùng một lần trên một nhóm hữu hạn $G$ với một khóa cho hai thông điệp: $c_1 = m_1 k$ và $c_2 = m_2 k$.

1. Hãy chỉ ra rằng $c_1 c_2^{-1} = m_1 m_2^{-1}$, nên một kẻ tấn công thấy cả hai bản mã biết được phần tử này.
2. Cho $G = \{0, 1\}^5$ với $c_1 = 01101$ và $c_2 = 11100$. Kẻ tấn công biết được từ nơi khác rằng $m_1 = 00111$. Hãy tìm $m_2$ và $k$.
3. Vì sao điều này không mâu thuẫn với @thm:secd-one-time-pad?
:::

::: exercise exr:secd-negligible-six {level=1}
Những hàm nào sau đây của $\lambda$ là không đáng kể?

1. $2^{-\lambda/100}$
2. $\lambda^{-100}$
3. $\lambda^{50}\, 2^{-\sqrt\lambda}$
4. $\lambda^{-\log_2 \lambda}$
5. $2^{-10 \log_2 \lambda}$
6. hàm bằng $2^{-\lambda}$ với $\lambda$ chẵn và bằng $\lambda^{-3}$ với $\lambda$ lẻ
:::

::: exercise exr:secd-two-forms {level=2}
Hãy chứng minh @prop:secd-two-forms. Chứng minh dùng ở đâu việc $b$ là một bit cân đối? Hãy đưa ra một kẻ tấn công có $p_0 = p_1$ mà đoán đúng với xác suất $0.9$ khi $\Pr[b = 1] = 0.9$.
:::

::: exercise exr:secd-tv-map {level=2}
Hãy chứng minh @prop:secd-tv-map bằng các bộ phân biệt. Sau đó chỉ ra rằng đẳng thức xảy ra khi $f$ là đơn ánh và không dùng lựa chọn ngẫu nhiên nào, và đưa ra một ví dụ có $\Delta(X, Y) = 1$ và $\Delta(f(X), f(Y)) = 0$.
:::

::: exercise exr:secd-negligible-rules {level=2}
Hãy chứng minh ba quy tắc của @prop:secd-negligible-rules. Với mỗi quy tắc, hãy nói bạn chọn $\lambda_0$ thế nào.
:::

::: exercise exr:secd-five-messages {level=2}
Cho $\mathcal{M} = \mathcal{Y} = \mathbb{Z}/5$, cho $k$ phân phối đều trên $\{0, 1, 2, 3\}$, và cho $\mathrm{Enc}(k, m) = m + k$.

1. Hãy tìm hai thông điệp và một bản mã vi phạm dạng 3 của @prop:secd-perfect-forms.
2. Hãy tìm lợi thế lớn nhất của một kẻ tấn công trong trò chơi một thông điệp.
:::

::: exercise exr:secd-difference {level=2}
Hãy chứng minh @lem:secd-difference. Sau đó tìm các biến cố có $\lvert \Pr[A] - \Pr[B] \rvert = \Pr[F] = 1/2$.
:::

::: exercise exr:secd-vigenere-game {level=2}
Hệ mã Vigenère có một khóa phân phối đều gồm $t$ chữ cái, và các thông điệp có $n$ chữ cái.

1. Hãy chỉ ra rằng nó có độ mật hoàn hảo với $n \le t$.
2. Với $n = t + 1$, hãy đưa ra một kẻ tấn công có lợi thế $1/2$ trong trò chơi một thông điệp.
:::

::: exercise exr:secd-runs {level=2}
1. @thm:secd-amplify cần bao nhiêu lần chạy với $\varepsilon = 0.01$ và $\delta = 2^{-128}$, và với $\varepsilon = 0.05$ và $\delta = 2^{-40}$?
2. Một thuật toán tìm ra một khóa bí mật với xác suất $\varepsilon$ trong mỗi lần chạy, và một phép thử cho biết một khóa có đúng hay không. Hãy chỉ ra rằng $n \ge \log(1/\delta)/\varepsilon$ lần chạy độc lập tìm ra khóa, chỉ trừ một xác suất không quá $\delta$. So sánh các con số với $\varepsilon = 0.1$ và $\delta = 2^{-40}$ với 1387.
3. Vì sao phép bỏ phiếu cần $1/\varepsilon^2$ lần chạy, còn phép tìm kiếm chỉ cần $1/\varepsilon$?
:::

::: exercise exr:secd-shannon-second {level=3}
Hãy chứng minh phần 2 của @thm:secd-shannon. Dùng các khóa $k_m$ trong chứng minh của phần 1 cho một bản mã cố định, và so sánh các xác suất của những khóa này.
:::

::: exercise exr:secd-indist-equivalence {level=3}
Hãy chứng minh @prop:secd-indist-equivalence. Với mỗi khẳng định, hãy nêu bộ phân biệt mà bạn dựng, thời gian chạy của nó, và chặn cho lợi thế của nó. Sau đó nói vì sao chứng minh của tính bắc cầu không bao quát một chuỗi gồm $\lambda$ bước.
:::

::: exercise exr:secd-approximate-secrecy {level=3}
Cho $0 \le \varepsilon < 1$. Giả sử với mọi thông điệp $m, m'$ của một hệ mã, mọi bộ phân biệt giữa $\mathrm{Enc}(K, m)$ và $\mathrm{Enc}(K, m')$ có lợi thế không quá $\varepsilon$, không giới hạn thời gian của nó. Hãy chứng minh $\lvert \mathcal{K} \rvert \ge (1 - \varepsilon) \lvert \mathcal{M} \rvert$. Điều này nói gì với khóa 128 bit và thông điệp 256 bit?
:::

::: exercise exr:secd-one-not-two {level=3}
Trong trò chơi hai thông điệp, $\mathcal{A}$ gửi hai cặp $(m_0, m_0')$ và $(m_1, m_1')$ gồm các thông điệp có cùng độ dài. Nó nhận $\mathrm{Enc}(k, m_b)$ và $\mathrm{Enc}(k, m_b')$ dưới một khóa, và đoán $b$.

1. Hãy chỉ ra rằng mọi hệ mã có từ hai thông điệp trở lên và có $\mathrm{Enc}$ không dùng lựa chọn ngẫu nhiên đều thua trò chơi này, với lợi thế $1/2$ của kẻ tấn công.
2. Cho một hệ mã an toàn cho một thông điệp, với các khóa trong $\{0, 1\}^\kappa$. Hệ mã mới chọn $k \leftarrow \mathrm{Gen}$ và $r_0 \leftarrow \{0, 1\}^\kappa$ rồi đặt $r_1 = r_0 \oplus k$. Khóa của nó là $(k, r_0)$. Để mã hóa $m$, nó chọn $j \leftarrow \{0, 1\}$ và gửi $(\mathrm{Enc}(k, m), j, r_j)$. Hãy chỉ ra rằng nó an toàn cho một thông điệp, và đưa ra một kẻ tấn công có lợi thế ít nhất $1/4$ trong trò chơi hai thông điệp.
3. Hãy thử chứng minh sự an toàn cho hai thông điệp bằng một lập luận lai có hai bước. Bước nào thất bại?
:::

::: exercise exr:secd-unicity {level=4 source=shannon1949c}
Bao nhiêu chữ cái của một hệ mã thay thế thì xác định được văn bản? Ước lượng của Shannon [@shannon1949c] dùng hai giả thiết. Trong $26^n$ từ gồm $n$ chữ cái, có $2^{rn}$ từ là văn bản có nghĩa. Một khóa sai giải mã bản mã thành một từ phân phối đều.

1. Hãy chỉ ra rằng số kỳ vọng các khóa sai cho một văn bản có nghĩa là $(26! - 1)\, 2^{rn}/26^n$.
2. Hãy chỉ ra rằng số này nhỏ hơn 1 với $n \ge n_0 = \log_2 26! / (\log_2 26 - r)$. Tính $n_0$ với $r = 1.5$, một ước lượng cho tiếng Anh.
3. Một kẻ tấn công chỉ dùng tần suất của từng chữ cái, có entropy $r = 4.1758$ bit. Giờ $n_0$ là bao nhiêu?
4. Ước lượng này cho gì với đệm dùng một lần trên các từ gồm $n$ chữ cái? Hãy nêu một điểm yếu của giả thiết thứ hai với hệ mã thay thế.
:::

::: exercise exr:secd-semantic-sampler {level=4 source=goldwassermicali1984}
Hãy cho kẻ tấn công biết đôi điều về thông điệp, điều này làm mạnh thêm định nghĩa của Goldwasser và Micali [@goldwassermicali1984]. Cho một bộ lấy mẫu $M(1^\lambda)$ hiệu quả và trả về $(m, h, y)$, gồm một thông điệp $m \in \{0, 1\}^{\ell(\lambda)}$, một gợi ý $h$ và một đích $y$. Kẻ tấn công $\mathcal{A}$ nhận $1^\lambda$, $\mathrm{Enc}(k, m)$ và $h$, bộ mô phỏng $\mathcal{A}'$ nhận $1^\lambda$ và $h$, và cả hai muốn tìm $y$. Hệ mã có độ an toàn ngữ nghĩa với gợi ý nếu mỗi $\mathcal{A}$ hiệu quả có một $\mathcal{A}'$ hiệu quả với tính chất này: với mỗi bộ lấy mẫu, hai xác suất thành công khác nhau một hàm không đáng kể.

1. Hãy chỉ ra rằng sự an toàn cho một thông điệp cho độ an toàn ngữ nghĩa với gợi ý.
2. Hãy chỉ ra chiều ngược lại. Hãy để bộ lấy mẫu chạy phần đầu của một kẻ tấn công trong trò chơi một thông điệp.
3. Cho phân phối của $m$ và hàm $f$ là bất kỳ, có thể không tính được trong thời gian đa thức. Cho hiệu @eq:secd-semantic ít nhất là $\varepsilon$ với một $\lambda$ nào đó, với bộ mô phỏng của @thm:secd-semantic. Hãy tìm một thông điệp $m$ và một xâu $y$ có tính chất này: các xác suất để $\mathcal{A}$ trả về $y$ trên các bản mã của $m$ và của $0^{\ell(\lambda)}$ khác nhau ít nhất $\varepsilon$.
:::

::: exercise exr:secd-compute {level=2 compute=true}
Các hàm `Ones` và `Best` của gói `games` cho phân phối của số các số 1 và bộ phân biệt tốt nhất. Hãy tính khoảng cách từ dãy đệm lệch với $\Pr[1] = 0.6$ đến phân phối đều cho 10, 100 và 200 bit. Vì sao chỉ cần dùng số các số 1? Từ độ dài nào trở đi thì khoảng cách lớn hơn $1/2$?
:::

::: exercise exr:secd-lean {level=2 lean=true}
Chứng minh của @thm:secd-one-time-pad nói rằng với mỗi thông điệp $m$ và mỗi bản mã $c$ có đúng một khóa. Hãy chứng minh điều đó trong Lean. Mathlib có `Group.mulLeft_bijective m`, nói rằng ánh xạ `fun k => m * k` là song ánh.

```lean
example {G : Type*} [Group G] (m c : G) : ∃! k : G, m * k = c := by
  sorry
```
:::
