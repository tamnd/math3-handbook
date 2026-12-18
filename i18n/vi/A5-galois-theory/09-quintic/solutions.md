---
title: Lời giải
source: content/A5-galois-theory/09-quintic/solutions.md
source_hash: "42bbe158"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:quin-general
1. $t_1^2 + t_2^2 + t_3^2 = (t_1 + t_2 + t_3)^2 - 2(t_1t_2 + t_1t_3 + t_2t_3) = e_1^2 - 2e_2$.
2. Một chuyển vị đổi dấu $\delta$, còn một 3-chu trình giữ nguyên nó, nên nhóm con là $A_3$ khi $K$ không có đặc số 2. Theo định lý cơ bản, $E(\delta)$ là trường cố định của $A_3$, có bậc $[S_3 : A_3] = 2$ trên $E$.
3. Định lý cơ bản bắt đầu từ một mở rộng Galois, và lúc đầu ta chưa biết $F/E$ có là Galois không, cũng chưa biết nhóm của nó. Định lý Artin bắt đầu từ một nhóm hữu hạn các tự đẳng cấu, ở đây là $S_n$, và cho ra mở rộng Galois $F/F^{S_n}$ có nhóm đó.
:::

::: answer chk:quin-abel-ruffini
1. Có. Nhóm $S_4$ của nó giải được, nên nó giải được bằng căn thức theo tiêu chuẩn Galois (@thm:kumm-criterion), và phương pháp Ferrari (@thm:kumm-quartic) cho công thức.
2. Đa thức bậc năm $x^5 - 2$, với nhóm $F_{20}$ cấp 20 (@prop:kumm-x5-minus-2).
3. Trường cố định của $A_5$ là $E(\sqrt\Delta)$, trong đó $\sqrt\Delta = \delta = \prod_{i < j}(t_i - t_j)$. Nó là mở rộng căn trên $E$ vì $\delta^2 = \Delta$ nằm trong $E$.
:::

::: answer chk:quin-example
1. Nó là đa thức Eisenstein tại 3: số nguyên tố 3 chia hết $-6$ và $3$, nó không chia hết hệ số cao nhất 1, và 9 không chia hết 3.
2. Các giá trị là $-17$, $8$, $3$, $-2$ và $23$. Dấu đổi trên $(-2, -1)$, $(0, 1)$ và $(1, 2)$, nên có ít nhất ba nghiệm thực. Đạo hàm $5x^4 - 6$ có hai không điểm thực, nên theo định lý Rolle có nhiều nhất ba nghiệm. Vậy có đúng ba nghiệm.
3. Cấp của một hoán vị là bội chung nhỏ nhất của các độ dài chu trình của nó. Các độ dài cộng lại bằng 5, và bội chung nhỏ nhất của chúng bằng 5 chỉ khi một trong chúng bằng 5.
:::

::: answer chk:quin-prime-degree
1. Ở đây $m = 1$, nên $g = (x^2 + 2)\,x\,(x^2 - 4) = x^5 - 2x^3 - 8x$ và $f = x^5 - 2x^3 - 8x - 2$. Nó là đa thức Eisenstein tại 2: số nguyên tố 2 chia hết $-2$, $-8$ và $-2$, và 4 không chia hết 2.
2. Bậc 4 không là số nguyên tố. Nhóm có một phần tử cấp 2 theo định lý Cauchy nhưng không nhất thiết có một 4-chu trình, và một 4-chu trình cùng với một chuyển vị có thể sinh ra một nhóm cấp 8 (@exr:quin-s4-not-generated).
3. Không. Phép liên hợp phức cố định mọi nghiệm, nên nó cho phần tử đơn vị và không cho chuyển vị nào. Khi đó nhóm được tìm bằng các cách khác, như với đa thức bậc năm của @fig:quin-cos11.
:::

::: answer chk:quin-solvable
1. Mười phần tử là năm phép tịnh tiến $k \mapsto k + b$ và năm ánh xạ $k \mapsto -k + b$, với $b \in \mathbb{Z}/5$. Ánh xạ $k \mapsto -k$ cố định 0, đổi chỗ 1 với 4 và 2 với 3, nên nó là $(1\ 4)(2\ 3)$.
2. Mọi phần tử của $S_4$ này cố định điểm 5, nên không phần tử nào gửi 5 thành 1.
3. Một nhóm con bắc cầu cấp 10 liên hợp với $D_5$ theo @thm:quin-transitive-s5, và nhóm này giải được, nên đa thức bậc năm đó giải được bằng căn thức. Theo @thm:quin-galois-prime, $L = \mathbb{Q}(\alpha, \beta)$ với hai nghiệm bất kỳ.
:::

::: answer chk:quin-beyond
1. Đa thức tối tiểu là $f(x - 1) = x^5 - 5x^4 + 10x^3 - 10x^2 + x + 5$. Theo @prop:quin-bring với $g = x + 1$, nó có cùng trường phân rã với $x^5 - 4x + 2$, nên nhóm của nó là $S_5$ (@thm:quin-example).
2. Lấy $\lambda = 2$, sao cho $\lambda^4 = 16$. Khi đó $32z^5 + 32z + 32 = 0$, tức là $z^5 + z + 1$.
3. Phần tử đơn vị cho 1. 6 trục qua các đỉnh đối diện mang mỗi trục 4 phép quay, tổng cộng 24. 10 trục qua các mặt đối diện mang mỗi trục 2 phép quay, tổng cộng 20. 15 trục qua các cạnh đối diện mang mỗi trục 1 phép quay, tổng cộng 15.
:::

## Bài tập

::: solution exr:quin-x5-6x-3-roots
Cho $f = x^5 - 6x + 3$. Khi đó $f(-2) = -17$, $f(-1) = 8$, $f(0) = 3$, $f(1) = -2$ và $f(2) = 23$. Vậy có một nghiệm trong mỗi khoảng $(-2, -1)$, $(0, 1)$ và $(1, 2)$. Đạo hàm $5x^4 - 6$ chỉ có hai không điểm thực $\pm(6/5)^{1/4}$, nên theo định lý Rolle, $f$ có nhiều nhất ba nghiệm thực. Các nghiệm gần $-1.6709$, $0.5055$ và $1.4016$.
:::

::: solution exr:quin-x5-5x-12-irreducible
Có. Tiêu chuẩn Eisenstein tại một số nguyên tố $q$ cần $q \mid 5$ và $q \mid 12$, và không số nguyên tố nào thỏa cả hai. Một phép tịnh tiến làm thay đổi các hệ số nhưng không thay đổi tính bất khả quy, vì $h(x) \mapsto h(x - 2)$ là một tự đẳng cấu vành của $\mathbb{Q}[x]$. Ở đây
$$ f(x - 2) = x^5 - 10x^4 + 40x^3 - 80x^2 + 75x - 10 . $$
Số nguyên tố 5 chia hết $-10$, $40$, $-80$, $75$ và $-10$, và 25 không chia hết 10. Vậy $f(x - 2)$ bất khả quy theo tiêu chuẩn Eisenstein, và $f$ cũng vậy.
:::

::: solution exr:quin-which-transpositions
1. Cả mười, theo @prop:quin-cycle-transposition, vì 5 là số nguyên tố. Gói mã xác nhận điều này: `GroupOrder(5, "(1 2 3 4 5)", tau)` bằng 120 với mỗi $\tau$.
2. Lấy các cặp $\{1, 4\}$, $\{2, 5\}$ và $\{3, 6\}$. 6-chu trình gửi chúng thành $\{2, 5\}$, $\{3, 6\}$ và $\{4, 1\}$, và $(1\ 4)$ gửi mỗi cặp thành chính nó. Vậy mọi phần tử của nhóm gửi ba cặp thành ba cặp. Chuyển vị $(1\ 2)$ gửi $\{1, 4\}$ thành $\{2, 4\}$, không phải một trong ba cặp, nên nhóm không là $S_6$. Cấp của nó là 24.
:::

::: solution exr:quin-conjugation-type
Các nghiệm không thực đi thành từng cặp liên hợp, vì $f(\bar z) = \overline{f(z)}$. Vậy $5 - r$ chẵn và $r$ là 1, 3 hoặc 5. Phép liên hợp cố định các nghiệm thực và đổi chỗ mỗi cặp. Với $r = 5$ nó là phần tử đơn vị, với $r = 3$ là một chuyển vị, và với $r = 1$ là tích của hai chuyển vị rời nhau.
:::

::: solution exr:quin-x5-6x-3-group
Đa thức là đa thức Eisenstein tại 3, nên nó bất khả quy. Nó có đúng ba nghiệm thực (@exr:quin-x5-6x-3-roots), nên có đúng hai nghiệm không thực. Theo @thm:quin-prime-two-nonreal với $p = 5$, nhóm của nó là $S_5$. Trường phân rã có bậc $\lvert S_5\rvert = 120$.
:::

::: solution exr:quin-s4-not-generated
1. Vẽ hình vuông có các đỉnh $1, 2, 3, 4$ theo thứ tự. 4-chu trình $(1\ 2\ 3\ 4)$ là phép quay một phần tư vòng. Chuyển vị $(1\ 3)$ là phép đối xứng qua đường chéo đi qua 2 và 4. Cả hai gửi các cạnh của hình vuông thành các cạnh, nên nhóm nằm trong nhóm đối xứng của hình vuông, có cấp 8. Nó chứa phép quay cấp 4 và một phép đối xứng nằm ngoài các phép quay, nên nó có cấp 8.
2. Liên hợp $(1\ 2)$ bởi các lũy thừa của $(1\ 2\ 3\ 4)$ cho $(2\ 3)$ và $(3\ 4)$. Các chuyển vị kề nhau sinh ra $S_4$ (@prop:alt-transpositions-generate).
3. Lũy thừa của $\sigma = (1\ 2\ 3\ 4)$ gửi 1 thành 3 là $\sigma^2 = (1\ 3)(2\ 4)$. Nó không là một 4-chu trình, vì 2 chia hết 4, nên bước đánh số lại thất bại.
:::

::: solution exr:quin-x5-x-1
1. Đạo hàm $5x^4 - 1$ triệt tiêu tại $\pm a$ với $a = 5^{-1/4} \approx 0.6687$. Vậy $f$ tăng trên $(-\infty, -a)$, giảm trên $(-a, a)$ và tăng trên $(a, \infty)$. Giá trị cực đại địa phương $f(-a) = a - a^5 - 1 = \tfrac45 a - 1 \approx -0.465$ là số âm. Vậy $f$ âm trên $(-\infty, a]$ và có đúng một nghiệm thực, nằm trong $(1, 2)$ vì $f(1) = -1$ và $f(2) = 29$.
2. Với một nghiệm thực, có hai cặp liên hợp, nên phép liên hợp phức là tích của hai chuyển vị (@exr:quin-conjugation-type). Chứng minh của @thm:quin-example cần một chuyển vị, và không có chuyển vị nào xuất hiện.
3. Modulo 2, $(x^2 + x + 1)(x^3 + x^2 + 1) = x^5 + 2x^4 + 2x^3 + 2x^2 + x + 1 = x^5 + x + 1$, và đây là $f$ vì $-1 = 1$. Cho $\pi$ là một phần tử kiểu $(2, 3)$, tức là một chuyển vị nhân với một 3-chu trình rời nó. Khi đó $\pi^3$ là chuyển vị đó. Nhóm bắc cầu bậc 5, nên nó có một 5-chu trình, như trong chứng minh của @thm:quin-example. Theo @prop:quin-cycle-transposition, nó là $S_5$. Tính bất khả quy đúng vì $f$ bất khả quy modulo 5. Cho $\beta$ là một nghiệm của $x^5 - x - 1$ trên $\mathbb{F}_5$. Ánh xạ Frobenius gửi $\beta$ thành $\beta^5 = \beta + 1$, nên các lũy thừa của nó đưa $\beta$ qua $\beta, \beta + 1, \dots, \beta + 4$. Đây là năm liên hợp khác nhau, nên $\beta$ có bậc 5 trên $\mathbb{F}_5$. Một phân tích của $f$ trên $\mathbb{Z}$ thành các nhân tử monic sẽ rút gọn thành một phân tích modulo 5.
:::

::: solution exr:quin-x5-2-two-roots
Trường $\mathbb{Q}(\alpha, \alpha\zeta)$ chứa $\zeta = (\alpha\zeta)/\alpha$, nên nó chứa $\mathbb{Q}(\alpha, \zeta)$, trường này chứa cả năm nghiệm $\alpha\zeta^k$. Nó nằm trong trường phân rã, nên nó bằng trường phân rã. Bậc của nó là 20 (@prop:kumm-x5-minus-2). Một tự đẳng cấu cố định $\alpha$ và $\alpha\zeta$ thì cố định $\zeta$, nên nó cố định mọi nghiệm và là phần tử đơn vị. Đây là mệnh đề 2 của @thm:quin-galois-prime cho nhóm giải được $F_{20}$.
:::

::: solution exr:quin-cos11
Viết $d_k = \zeta^k + \zeta^{-k}$. Định lý nhị thức cho
$$ c^2 = d_2 + 2, \quad c^3 = d_3 + 3d_1, \quad c^4 = d_4 + 4d_2 + 6, \quad c^5 = d_5 + 5d_3 + 10d_1 . $$
Vậy $c^5 + c^4 - 4c^3 - 3c^2 + 3c + 1 = d_5 + d_4 + d_3 + d_2 + d_1 + 1$. Đây là $1 + \zeta + \dots + \zeta^{10} = 0$. Về tính bất khả quy, $\zeta$ là một nghiệm của $x^2 - cx + 1$ trên $\mathbb{Q}(c)$, nên $[\mathbb{Q}(\zeta) : \mathbb{Q}(c)] \le 2$ và $[\mathbb{Q}(c) : \mathbb{Q}] \ge 5$. Đa thức tối tiểu của $c$ chia hết đa thức bậc năm này và có bậc ít nhất 5, nên nó chính là đa thức bậc năm đó.
:::

::: solution exr:quin-septic
Vì $\lvert g\rvert \ge 135 > 2$ tại sáu điểm $\pm 1, \pm 3, \pm 5$, đa thức $f = g - 2$ có dấu của $g$ tại đó. Các dấu tại $-5, -3, -1, 1, 3, 5$ là $-, +, -, +, -, +$, với năm lần đổi dấu. Vậy $f$ có một nghiệm trong mỗi khoảng trong năm khoảng. Các hệ số $-18$, $24$, $128$ và $-2$ chẵn, và 4 không chia hết 2, nên $f$ là đa thức Eisenstein tại 2 và bất khả quy. Với đúng năm nghiệm thực, nó có hai nghiệm không thực, và theo @thm:quin-prime-two-nonreal với $p = 7$, nhóm của nó là $S_7$, có cấp 5040.
:::

::: solution exr:quin-compute-search
1. `RealRoots` cho 3 với $x^5 - 4x + 2$, 1 với $x^5 - x - 1$ và 5 với đa thức bậc bảy, như phép kiểm thử `TestRealRoots` kiểm tra.
2. `Search(20)` trả về 96 tam thức, trong đó có $x^5 - 4x + 2$ với số nguyên tố 2 và $x^5 - 6x + 3$ với số nguyên tố 3. Mỗi tam thức bất khả quy theo tiêu chuẩn Eisenstein, có bậc nguyên tố 5, với đúng hai nghiệm không thực. Vậy @thm:quin-prime-two-nonreal cho nhóm $S_5$.
3. Đếm bằng `RealRoots` mà không có phép thử nào khác cho 422 tam thức có ba nghiệm thực phân biệt. Không phải tất cả đều bất khả quy. Với $b = 0$, đa thức $x(x^4 + a)$ có ba nghiệm thực $0, \pm\lvert a\rvert^{1/4}$ khi $a < 0$. Và $x^5 - 20x - 19$ có nghiệm $-1$. Một hệ đại số máy tính tìm ra 348 tam thức bất khả quy trong 422 tam thức đó.
:::

::: solution exr:quin-lean-s5
Bổ đề cần $5 \le \#(\mathrm{Fin}\ n)$ như các lực lượng, và `simpa` biến điều đó thành $5 \le n$.

```lean
example (n : ℕ) (hn : 5 ≤ n) : ¬ Group.IsSolvable (Equiv.Perm (Fin n)) := by
  apply Equiv.Perm.not_isSolvable
  simpa using hn
```

Với $n = 5$, Mathlib cũng có trường hợp riêng `Equiv.Perm.not_isSolvable_fin_5`.
:::

::: solution exr:quin-transitive-transposition
Quan hệ này phản xạ và đối xứng. Nếu $(i\ j)$ và $(j\ k)$ nằm trong $G$ với $i \neq k$, thì $(j\ k)(i\ j)(j\ k) = (i\ k)$ nằm trong $G$, nên quan hệ có tính bắc cầu. Với $\sigma \in G$, $\sigma(i\ j)\sigma^{-1} = (\sigma(i)\ \sigma(j))$, nên $\sigma$ gửi mỗi lớp lên một lớp. Vì $G$ bắc cầu trên các điểm, nó bắc cầu trên các lớp, nên mọi lớp có cùng cỡ $s$, và $s$ chia hết $p$. Chuyển vị trong $G$ cho một lớp có hai điểm, nên $s = p$. Vậy một lớp chứa mọi điểm, mọi chuyển vị nằm trong $G$, và $G = S_p$.
:::

::: solution exr:quin-cycle-gcd
Cho $d = b - a$, và đọc các điểm modulo $n$. Liên hợp bởi $\sigma^j$ gửi $(a\ b)$ thành $(a + j\ \ b + j)$, nên nhóm $H$ chứa mọi $(i\ \ i + d)$.

Nếu $\gcd(d, n) = 1$, thì $\sigma^d$ là một $n$-chu trình, $i \mapsto i + d$. Các chuyển vị kề nhau $(i\ \ i + d)$ của nó nằm trong $H$, nên sau khi đánh số lại dọc theo $\sigma^d$, chúng sinh ra $S_n$ (@prop:alt-transpositions-generate).

Nếu $e = \gcd(d, n) > 1$, chia các điểm thành $e$ lớp modulo $e$. Vì $e \le d < n$, có ít nhất hai lớp, mỗi lớp có ít nhất hai điểm. Chu trình $\sigma$ gửi lớp của $i$ thành lớp của $i + 1$, và $(a\ b)$ giữ nguyên mỗi lớp, vì $a \equiv b \pmod e$. Vậy $H$ gửi các lớp thành các lớp. Chuyển vị $(1\ 2)$ thì không: nó gửi lớp của 1 thành một tập chứa 2 và một điểm khác của lớp của 1. Vậy $H \neq S_n$.
:::

::: solution exr:quin-solvable-prime
1. Nhóm con hoán tử $N'$ là nhóm con đặc trưng của $N$, nên nó chuẩn tắc trong $G$. Vì $N$ giải được và không tầm thường, $N' \neq N$, và tính tối tiểu cho $N' = \{e\}$. Vậy $N$ là nhóm abel. Cho $q$ là một số nguyên tố chia hết $\lvert N\rvert$. Các phần tử $x$ với $x^q = e$ lập thành một nhóm con đặc trưng của $N$, không tầm thường theo định lý Cauchy. Theo tính tối tiểu, nó là $N$.
2. Với $g \in G$, $g$ gửi $N$-quỹ đạo của $i$ lên $N$-quỹ đạo của $g(i)$, vì $gNg^{-1} = N$. Vì $G$ bắc cầu, mọi $N$-quỹ đạo có cùng cỡ, và cỡ đó chia hết $p$. Nó không bằng 1, vì $N \ne \{e\}$ di chuyển một điểm nào đó. Vậy $N$ bắc cầu, $p$ chia hết $\lvert N\rvert$ và $q = p$. Trong một nhóm abel bắc cầu, nhóm con ổn định của $i$ cũng cố định $n(i)$ với mỗi $n \in N$, nên nó cố định mọi điểm và tầm thường. Khi đó $\lvert N\rvert = p$ theo định lý quỹ đạo-nhóm con ổn định.
3. Đánh số các điểm bằng $\mathbb{Z}/p$ sao cho một phần tử sinh $\sigma$ của $N$ là $k \mapsto k + 1$. Với $\pi \in G$, $\pi\sigma\pi^{-1} = \sigma^a$ với một $a \neq 0$ nào đó, tức là $\pi(k + 1) = \pi(k) + a$. Với $b = \pi(0)$, điều này cho $\pi(k) = ak + b$. Như trong chứng minh của @thm:quin-galois-prime, một ánh xạ như vậy có hai điểm bất động là phần tử đơn vị.
:::

::: solution exr:quin-general-discriminant
Mỗi $\sigma$ hoán vị các cặp không thứ tự $\{i, j\}$, nên $\sigma(\delta) = \varepsilon(\sigma)\delta$ với $\varepsilon(\sigma) = \pm 1$, và $\varepsilon$ là một đồng cấu. Với $(1\ 2)$, nhân tử $t_1 - t_2$ đổi dấu. Với $k > 2$, các nhân tử $t_1 - t_k$ và $t_2 - t_k$ đổi chỗ cho nhau. Vậy $\varepsilon((1\ 2)) = -1$. Mọi chuyển vị đều liên hợp, nên $\varepsilon$ bằng $-1$ trên mỗi chuyển vị, và $\varepsilon = \operatorname{sgn}$.

Vậy $A_n$ cố định $\delta$, còn một hoán vị lẻ thì không, vì $\delta \neq -\delta$ trong đặc số 0. Trường cố định của $A_n$ có bậc $[S_n : A_n] = 2$ trên $E$ theo định lý cơ bản. Nó chứa $E(\delta)$, trường này khác $E$ vì $\delta \notin F^{S_n} = E$. Vậy hai trường bằng nhau. Cuối cùng $\delta^2$ được $S_n$ cố định, nên nó nằm trong $E$.
:::

::: solution exr:quin-abel1826b
1. Vì $\sigma$ cố định $u \in E$, $\sigma(r)^p = u = r^p$, nên $\sigma(r) = \zeta^{k(\sigma)}r$ với một căn nguyên thủy bậc $p$ của đơn vị $\zeta \in K$. Vì $\sigma$ cố định $\zeta$, $\sigma\tau(r) = \zeta^{k(\tau)}\zeta^{k(\sigma)}r$, nên $k$ là một đồng cấu vào $\mathbb{Z}/p$. Nó không tầm thường, vì $r \notin E = F^{S_5}$, nên nó là toàn ánh.
2. Hạt nhân là một nhóm con chuẩn tắc của $S_5$ có chỉ số $p$. Các nhóm con chuẩn tắc của $S_5$ là $\{e\}$, $A_5$ và $S_5$ (@cor:alt-normal-sn), nên hạt nhân là $A_5$ và $p = 2$. Khi đó $\sigma(r) = \operatorname{sgn}(\sigma)r$, nên $r/\delta$ được $S_5$ cố định và nằm trong $E$.
3. Trên $E(\delta)$, cùng lập luận đó cho một đồng cấu từ $A_5$ lên $\mathbb{Z}/q$, với hạt nhân là một nhóm con chuẩn tắc của $A_5$ có chỉ số $q$. Vì $A_5$ là nhóm đơn, không có nhóm con nào như vậy. Vậy mọi căn về sau đều nằm trong $E(\delta)$, và tháp không bao giờ rời khỏi $E(\delta)$. Nhưng $t_1 \notin E(\delta)$, vì nhóm cố định của $E(\delta)$ là $A_5$, nhóm này di chuyển $t_1$.
:::

::: solution exr:quin-ruffini1799
1. Các nghiệm thỏa $t_1 + t_2 = -b$ và $t_1t_2 = c$. Vậy $(t_1 - t_2)^2 = (t_1 + t_2)^2 - 4t_1t_2 = b^2 - 4c$, và $\sqrt{b^2 - 4c} = \pm(t_1 - t_2)$.
2. Lấy $\mathbb{Q} \subseteq \mathbb{Q}(i) \subseteq \mathbb{Q}(i, \sqrt[3]{2})$, với các số mũ 2 và 3. Trường phân rã $\mathbb{Q}(\sqrt[3]{2}, \omega)$ có nhóm $S_3$, với một nhóm con chỉ số 2, nên trường con bậc hai duy nhất của nó là $\mathbb{Q}(\sqrt{-3})$. Trường đó không chứa $i$. Vậy căn $i$ của tháp này không là một hàm hữu tỉ của các nghiệm.
3. Galois không cần các căn nằm trong trường phân rã $L$. Theo @prop:kumm-radical-galois-closure, tháp nằm trong một mở rộng căn $M$ là Galois trên $K$, với nhóm giải được. Phép hạn chế gửi $\operatorname{Gal}(M/K)$ lên $\operatorname{Gal}(L/K)$, và một thương của một nhóm giải được là giải được.
:::
