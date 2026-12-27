---
title: "Bài tập"
source: content/C9-cryptography/06-discrete-logarithms/exercises.md
source_hash: "884ffe28"
translator: agent
reviewed_by: ""
---

::: exercise exr:dlgc-exchange {level=1}
Tính $572^{456} \bmod 2039$ và $1777^{123} \bmod 2039$ bằng phép bình phương lặp, và kiểm tra rằng cả hai đều cho giá trị chung 348 của @ex:dlgc-exchange. Mỗi phép lũy thừa cần bao nhiêu phép nhân modulo 2039?
:::

::: exercise exr:dlgc-decrypt {level=1}
Bên nhận của @ex:dlgc-elgamal có khóa bí mật $x = 123$. Giải mã bản mã $(1777, 930)$ từng bước: tìm $1777^{123} \bmod 2039$, nghịch đảo của số này modulo 2039, và thông điệp.
:::

::: exercise exr:dlgc-parity {level=1}
Cho $p = 2039$ và $r = 7$, một căn nguyên thủy. Chỉ dùng tiêu chuẩn Euler, tìm tính chẵn lẻ của chỉ số của $2$, của $5$ và của $11$ theo cơ số 7. So sánh hai câu trả lời đầu với các lôgarit $L_2 = 1344$ và $L_5 = 664$ của @ex:dlgc-index-calculus.
:::

::: exercise exr:dlgc-order {level=2}
Chứng minh @prop:dlgc-order. Trong phần 1, đếm các phép toán nhóm của phép lũy thừa $(g^b)^a$ bằng phép bình phương lặp. Trong phần 2, chỉ ra rằng bộ phân biệt trả về 1 với xác suất đúng bằng $\varepsilon$ trong thế giới thật và với xác suất đúng bằng $1/q$ trong thế giới ngẫu nhiên.
:::

::: exercise exr:dlgc-randomize {level=2}
Chứng minh @lem:dlgc-randomize. Cố định các số mũ $(x, y, z)$ của bộ ba. Chỉ ra rằng với $d = 0$, mỗi bộ ba Diffie-Hellman đến từ đúng $q$ lựa chọn của $(u, v, w)$. Chỉ ra rằng với $d \ne 0$, ánh xạ $(u, v, w) \mapsto (x', y', z')$ của @eq:dlgc-randomize là một song ánh của $(\mathbb{Z}/q\mathbb{Z})^3$. Chứng minh dùng giả thiết $q$ nguyên tố ở đâu?
:::

::: exercise exr:dlgc-double {level=2}
Không dùng khóa bí mật, hãy sửa bản mã $(1777, 930)$ của @ex:dlgc-elgamal thành một bản mã của $2m$, trong đó $m$ là thông điệp chưa biết, và kiểm tra với $x = 123$ rằng bản mã mới được giải mã thành $1060$. Sau đó chỉ ra cách mà bất kỳ ai cũng biến được một bản mã ElGamal của $m$ thành một bản mã của $m$ có phân phối của một lần mã hóa mới của $m$.
:::

::: exercise exr:dlgc-elgamal-bit {level=2}
Chạy ElGamal trong nhóm đầy đủ $(\mathbb{Z}/p\mathbb{Z})^\times$ với một căn nguyên thủy $g$ và các thông điệp $1, \ldots, p - 1$. Chỉ ra rằng ký hiệu Legendre của $m$ tính được từ $pk$ và bản mã với $O(\log p)$ phép nhân. Sau đó dựng một kẻ tấn công có lợi thế $\frac12$ trong trò chơi chọn bản rõ.
:::

::: exercise exr:dlgc-pohlig-hellman {level=2}
Số $5$ là một căn nguyên thủy modulo số nguyên tố $2017$, và $2016 = 2^5 \cdot 3^2 \cdot 7$. Dùng @prop:eccr-pohlig-hellman để tìm $x$ với $5^x \equiv 1000 \pmod{2017}$: tìm $x$ modulo $32$ từng bit một, $x$ modulo $9$ từng chữ số một và $x$ modulo $7$, rồi ghép các kết quả lại. Vì sao một nhóm có cấp này là một lựa chọn tồi cho cuộc trao đổi?
:::

::: exercise exr:dlgc-index-target {level=2}
Dùng các lôgarit $L_2 = 1344$, $L_3 = 1278$, $L_5 = 664$ và $L_7 = 1$ của @ex:dlgc-index-calculus để tìm chỉ số của $1777$ theo cơ số 7 modulo 2039. Sau đó tìm $y$ với $4^y \equiv 1777$, như ở cuối ví dụ. Chương trình tìm thấy giá trị trơn đầu tiên của $1777 \cdot 7^s$ tại $s = 36$.
:::

::: exercise exr:dlgc-safe-prime {level=2}
Cho $p = 2q + 1$, trong đó $q > 2$ và $p$ là các số nguyên tố, và cho $\mathbb{G}$ là nhóm các bình phương modulo $p$.

1. Chỉ ra rằng $\mathbb{G}$ là nhóm con cấp $q$ duy nhất của $(\mathbb{Z}/p\mathbb{Z})^\times$, và $y \in \mathbb{G}$ khi và chỉ khi $y^q \equiv 1 \pmod p$.
2. Chỉ ra rằng $-1$ không phải là một bình phương modulo $p$. Suy ra rằng với mỗi $m \in \{1, \ldots, q\}$, đúng một trong hai số $m$ và $p - m$ thuộc $\mathbb{G}$, và điều này cho một cách mã hóa các số nguyên $1, \ldots, q$ thành các phần tử của $\mathbb{G}$ và ngược lại.
3. Trong nhóm mẫu, mã hóa $3$ và $7$.
:::

::: exercise exr:dlgc-squares {level=3}
Cho $\mathbb{G}$ là một nhóm cyclic cấp nguyên tố lẻ $q$ với phần tử sinh $g$. Bài toán bình phương yêu cầu tìm $g^{a^2}$ khi biết $g^a$.

1. Chỉ ra rằng một thuật toán luôn giải được bài toán bình phương cho một thuật toán cho bài toán tính toán với ba lần gọi.
2. Giả sử thuật toán cho bài toán bình phương thành công với xác suất $\varepsilon$ trên một phần tử $g^a$ phân phối đều. Ngẫu nhiên hóa mỗi lần gọi và chỉ ra rằng bài toán tính toán được giải với xác suất ít nhất là $3\varepsilon - 2$ trên mọi đầu vào.
3. Chỉ ra rằng, ngược lại, một thuật toán cho bài toán tính toán với lợi thế $\varepsilon$ cho một thuật toán cho bài toán bình phương thành công với xác suất $\varepsilon$ trên mọi đầu vào.
:::

::: exercise exr:dlgc-hashed-elgamal {level=3}
Chứng minh @prop:dlgc-hashed-elgamal. Viết đầy đủ các trò chơi $G_0$ và $G_1$, và chỉ ra rằng hai trò chơi trùng nhau cho đến biến cố $E$. Sau đó chỉ ra rằng $\mathcal{B}$ trả lời các truy vấn máy tiên tri của $\mathcal{A}$ với phân phối đúng, kể cả các truy vấn mà $\mathcal{A}$ hỏi sau bản mã thách đấu.
:::

::: exercise exr:dlgc-generic-cdh {level=3}
Trong mô hình nhóm tổng quát, một thuật toán tổng quát cho bài toán tính toán nhận $\sigma(1)$, $\sigma(x)$ và $\sigma(y)$ với $x, y$ độc lập và phân phối đều, và thắng nếu trả về xâu $\sigma(xy)$. Chỉ ra rằng với nhiều nhất là $m$ lần gọi máy tiên tri, thuật toán thắng với xác suất không vượt quá
$$ \frac{(m + 3)(m + 2)}{2q} + \frac{2}{q} + \frac{1}{q - m - 3} . $$
Dùng chứng minh của @thm:dlgc-generic-bound với các đa thức $a + bX + cY$, và kết quả sau đây: một đa thức khác không có bậc toàn phần $k$ theo hai biến trên $\mathbb{Z}/q\mathbb{Z}$ triệt tiêu tại một điểm phân phối đều với xác suất không vượt quá $k/q$.
:::

::: exercise exr:dlgc-light-fails {level=3}
Chỉ ra rằng hệ rút gọn của Cramer và Shoup (@def:dlgc-cramer-shoup) không an toàn trước tấn công chọn bản mã theo nghĩa của @def:rsac-pke-security. Hãy dựng một kẻ tấn công hỏi một truy vấn giải mã sau bản mã thách đấu và có lợi thế $\frac12$. Vì sao cùng truy vấn đó thất bại trước hệ đầy đủ, trừ khi kẻ tấn công tìm được một va chạm của hàm băm?
:::

::: exercise exr:dlgc-cramer-shoup-full {level=4 source=cramershoup1998}
Chứng minh @prop:dlgc-cramer-shoup-full với một cận có dạng
$$ \mathrm{Adv}(\mathcal{A}) \le \mathrm{Adv}_{\mathrm{DDH}}(\mathcal{B}_1) + \mathrm{Adv}_{\mathrm{CR}}(\mathcal{B}_2) + \frac{Q + 1}{q} . $$
Đi theo ba bước của chứng minh của @thm:dlgc-cramer-shoup. Các truy vấn sau bản mã thách đấu chia thành ba trường hợp: cùng $(u_1, u_2, e)$ như bản mã thách đấu, một bộ ba khác có cùng giá trị băm, và một giá trị băm khác.
:::

::: exercise exr:dlgc-relations {level=4 source=adleman1979}
Gọi $\Psi(x, B)$ là số các số nguyên $B$-trơn trong $[1, x]$. Giả sử $\Psi(x, x^{1/u}) = x\, u^{-u(1 + o(1))}$ khi $u \to \infty$ và $u < (\ln x)^{1/2}$, giả sử một lũy thừa $r^k \bmod p$ trơn với xác suất bằng xác suất để một số nguyên phân phối đều nhỏ hơn $p$ là trơn, và giả sử khoảng $\pi(B)$ hệ thức đạt hạng đầy đủ. Giả sử thêm rằng phép kiểm tra một số nguyên nhỏ hơn $p$ có $B$-trơn hay không tốn $L_p[1/2, o(1)]$ phép toán. Cuối cùng, giả sử một hệ thưa gồm $n$ phương trình được giải với $n^{2 + o(1)}$ phép toán. Đặt $B = L_p[1/2, c]$. Chỉ ra rằng các hệ thức tốn $L_p[1/2, c + 1/(2c)]$ và phần đại số tuyến tính tốn $L_p[1/2, 2c]$, và lựa chọn $c = 1/\sqrt{2}$ cho tổng chi phí $L_p[1/2, \sqrt{2}]$. Chi phí của các hệ thức và tổng chi phí trở thành bao nhiêu nếu mỗi phép kiểm tra là phép chia thử thông thường cho $\pi(B)$ số nguyên tố không vượt quá $B$?
:::

::: exercise exr:dlgc-compute {level=2 compute=true}
Hàm `Kangaroo` của gói `dlog` chạy @alg:dlgc-kangaroo. Tìm $\log_4 572$ modulo 2039 với $(k, N) = (5, 20)$, $(6, 32)$, $(7, 48)$ và $(8, 64)$, và đếm các bước nhảy. Với mỗi bộ tham số, chạy hàm trên toàn bộ 1019 phần tử đích và đếm số lần thất bại. Một bộ tham số thất bại trên phần lớn các phần tử đích. Giải thích vì sao các lần thất bại của một bộ tham số không độc lập từ phần tử đích này sang phần tử đích khác.
:::

::: exercise exr:dlgc-lean {level=2 lean=true}
Các số mũ của một phần tử nhóm chỉ có ý nghĩa modulo cấp của phần tử đó. Chứng minh điều này trong Lean cho một phần tử cấp 1019, cấp của nhóm mẫu. Mathlib có `pow_eq_pow_iff_modEq`, nói rằng `x ^ n = x ^ m ↔ n ≡ m [MOD orderOf x]`.

```lean
example {G : Type*} [Group G] (g : G) (a b : ℕ) (h : orderOf g = 1019) :
    g ^ a = g ^ b ↔ a % 1019 = b % 1019 := by
  sorry
```
:::
