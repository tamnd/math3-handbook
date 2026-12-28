---
title: "Giả thiết RSA"
source: content/C9-cryptography/05-rsa-encryption/03-rsac-assumption.md
source_hash: "3151ce5d"
translator: agent
reviewed_by: ""
---

Một hệ mã hóa khóa công khai cần một ánh xạ mà ai cũng tính được và không ai đảo ngược được, trừ người giữ một bí mật. Mục này đặt tên cho ánh xạ đó, phát biểu giả thiết mà RSA dựa vào, và chỉ ra rằng số mũ bí mật có giá trị ngang với các nhân tử của $N$.

::: definition def:rsac-trapdoor-permutation (Hoán vị cửa sập)
Một **hoán vị cửa sập** gồm ba thuật toán hiệu quả.

- Thuật toán $\mathrm{Gen}$ nhận $1^\lambda$ và trả về một cặp $(I, \tau)$. Phần công khai $I$ xác định một tập hữu hạn $D_I$, trong đó có thể chọn một phần tử phân phối đều một cách hiệu quả, và một hoán vị $f_I$ của $D_I$. Phần bí mật $\tau$ là cửa sập.
- Khi biết $I$ và $x \in D_I$, ta tính được giá trị $f_I(x)$ một cách hiệu quả.
- Thuật toán $\mathrm{Inv}$ nhận $\tau$ và $y \in D_I$, rồi trả về $f_I^{-1}(y)$.

Hoán vị là một chiều nếu với mọi kẻ tấn công hiệu quả $\mathcal{A}$, xác suất
$$ \Pr\bigl[\mathcal{A}(I, f_I(x)) = x\bigr], \qquad (I, \tau) \leftarrow \mathrm{Gen}(1^\lambda), \ x \leftarrow D_I , $$ {#eq:rsac-one-way}
là không đáng kể theo $\lambda$.
:::

Kẻ tấn công có phần công khai và ảnh của một điểm phân phối đều, và kẻ tấn công phải tìm điểm đó. Đây là một trò chơi trong đó $\mathcal{A}$ phải tìm một xâu, nên theo @def:secd-advantage, lợi thế của kẻ tấn công là xác suất thành công. Một hoán vị cửa sập chưa phải là một hệ mã hóa: hoán vị này không có lựa chọn ngẫu nhiên, và @prop:rsac-deterministic loại nó ra. @sec:rsac-padding dựng các hệ mã hóa từ một hoán vị cửa sập.

## Giải mã đúng với hàm Carmichael

Với RSA, phần công khai là $I = (N, e)$ và ánh xạ là $x \mapsto x^e \bmod N$. F1 chứng minh rằng ánh xạ này là một hoán vị khi $ed \equiv 1 \pmod{(p - 1)(q - 1)}$. Chứng minh đó chỉ dùng điều kiện $p - 1$ và $q - 1$ chia hết $ed - 1$. Vậy chứng minh vẫn đúng với một $d$ nhỏ hơn.

::: lemma lem:rsac-carmichael (Giải mã với $\lambda_C(N)$)
Cho $N = pq$ với các số nguyên tố $p \ne q$, và cho $e, d \ge 1$ thỏa mãn $ed \equiv 1 \pmod{\lambda_C(N)}$. Khi đó $x^{ed} \equiv x \pmod N$ với mọi số nguyên $x$. Vậy $x \mapsto x^e$ là một hoán vị của $\mathbb{Z}/N\mathbb{Z}$ có nghịch đảo $y \mapsto y^d$, và hoán vị này ánh xạ tập các phần tử khả nghịch $(\mathbb{Z}/N\mathbb{Z})^{\times}$ lên chính nó.
:::

::: proof
Theo @prop:ord-carmichael-formula ta có $\lambda_C(N) = \operatorname{lcm}(p - 1, q - 1)$, nên $p - 1$ chia hết $ed - 1$. Viết $ed - 1 = k(p - 1)$ với $k \ge 0$. Nếu $p \mid x$ thì cả hai vế của $x^{ed} \equiv x$ đều bằng $0$ theo môđun $p$. Trong trường hợp ngược lại, theo định lý Fermat nhỏ ta có $x^{p-1} \equiv 1 \pmod p$, và $x^{ed} = x \cdot (x^{p-1})^k \equiv x \pmod p$. Tương tự, $x^{ed} \equiv x \pmod q$, và định lý phần dư Trung Hoa (@thm:zn-crt-map) cho $x^{ed} \equiv x \pmod N$. Vậy $y \mapsto y^d$ là nghịch đảo trái và nghịch đảo phải của $x \mapsto x^e$. Một lũy thừa của một phần tử khả nghịch là một phần tử khả nghịch, nên cả hai ánh xạ đều biến phần tử khả nghịch thành phần tử khả nghịch.
:::

Số $d$ nhỏ nhất như vậy là nghịch đảo của $e$ theo môđun $\lambda_C(N)$, và số này có thể nhỏ hơn nghịch đảo theo môđun $\varphi(N)$. Với khóa mẫu, hai nghịch đảo này là $171703$ và $686811$. Theo @lem:rsac-carmichael và theo @prop:pc-rsa-correct, cả hai số đều giải mã được.

::: example ex:rsac-crt-form (Khóa mẫu ở dạng phần dư Trung Hoa)
@prop:prt-rsa-crt giải mã bằng hai phép lũy thừa nhỏ thay cho một phép lũy thừa lớn. Với khóa mẫu @eq:rsac-running-key, ta có
$$ \begin{aligned} d_p &= 171703 \bmod 1018 = 679, \\ d_q &= 171703 \bmod 1012 = 675, \\ q' &= 1013^{-1} \bmod 1019 = 849 . \end{aligned} $$ {#eq:rsac-crt-key}
Bản mã $c = 461920$ có $c \bmod p = 313$ và $c \bmod q = 1005$. Khi đó $m_1 = 313^{679} \bmod 1019 = 1005$ và $m_2 = 1005^{675} \bmod 1013 = 1011$. Tiếp theo, $h = 849 \cdot (1005 - 1011) \bmod 1019 = 1$, vì $849 \cdot 6 = 5094 = 5 \cdot 1019 - 1$. Vậy $m = 1011 + 1 \cdot 1013 = 2024$. Hai phép lũy thừa có số mũ khoảng 10 bit, so với 18 bit của $d$, và môđun có kích thước bằng một nửa.
:::

## Bài toán RSA

Kẻ tấn công của RSA thấy $N$ và $e$, và không bao giờ thấy $p$, $q$ hay $d$. Thuật toán $\mathrm{GenRSA}$ tạo khóa. Với đầu vào $1^\lambda$, thuật toán này chọn hai số nguyên tố khác nhau $p$ và $q$, mỗi số có $\lambda$ bit, chẳng hạn bằng phép kiểm tra Miller-Rabin (@alg:prt-miller-rabin). Thuật toán đặt $N = pq$, chọn $e > 1$ thỏa mãn $\gcd(e, \lambda_C(N)) = 1$, và tính $d = e^{-1} \bmod \lambda_C(N)$ bằng thuật toán Euclid mở rộng. Thuật toán trả về $(N, e, d)$. Số $e$ có thể được cố định, chẳng hạn $e = 3$ hoặc $e = 65537$, miễn là khi đó $\mathrm{GenRSA}$ chọn các số nguyên tố thỏa mãn $\gcd(e, p - 1) = \gcd(e, q - 1) = 1$.

::: definition def:rsac-rsa-problem (Bài toán RSA)
Trong **bài toán RSA**, một thuật toán $\mathcal{A}$ nhận $(N, e, y)$, trong đó $(N, e, d) \leftarrow \mathrm{GenRSA}(1^\lambda)$ và $y \leftarrow (\mathbb{Z}/N\mathbb{Z})^{\times}$, và thuật toán phải tìm $x$ thỏa mãn $x^e \equiv y \pmod N$. Lợi thế của $\mathcal{A}$ là xác suất để câu trả lời của $\mathcal{A}$ đúng, lấy trên các lựa chọn của $\mathrm{GenRSA}$, của $y$ và của $\mathcal{A}$. **Giả thiết RSA** cho $\mathrm{GenRSA}$ nói rằng mọi thuật toán hiệu quả $\mathcal{A}$ có lợi thế không đáng kể.
:::

Theo @lem:rsac-carmichael, $x \mapsto x^e$ là một hoán vị của tập các phần tử khả nghịch, nên $x$ là duy nhất và có phân phối đều, và $y$ là ảnh của $x$. Theo ngôn ngữ của @def:rsac-trapdoor-permutation, giả thiết RSA nói rằng $\mathrm{GenRSA}$ với $D_I = (\mathbb{Z}/N\mathbb{Z})^{\times}$, $f_I(x) = x^e$ và cửa sập $\tau = d$ là một hoán vị cửa sập một chiều. Có thể chọn một phần tử khả nghịch phân phối đều một cách hiệu quả: chọn $x$ trong $\{1, \ldots, N - 1\}$, và chọn lại nếu $\gcd(x, N) > 1$. Trong các số $1, \ldots, N - 1$, có đúng $p + q - 2$ số không khả nghịch, nên việc chọn lại xảy ra với xác suất $(p + q - 2)/(N - 1) < 1/p + 1/q < 2^{2 - \lambda}$.

Ai phân tích được $N$ thì giải được bài toán RSA. Từ $p$ và $q$ ta có $\lambda_C(N)$, rồi $d$, rồi $x = y^d$. Điều ngược lại có đúng không? Không ai biết. Người ta chưa biết phương pháp hiệu quả nào giải bài toán RSA mà không phân tích $N$, và cũng chưa biết chứng minh nào rằng mọi phương pháp như vậy đều cho các nhân tử. @sec:rsac-rabin chỉ ra một ánh xạ mà đối với ánh xạ đó, điều ngược lại đúng. Điều đã biết thì yếu hơn nhưng có ích: số mũ bí mật $d$ cho các nhân tử.

## Các nhân tử từ số mũ bí mật

Giả sử $d$ bị lộ, hoặc một người dùng nhận một cặp mới $(e, d)$ cho môđun cũ. Môđun này có còn an toàn cho những người khác không? Không. Công cụ ở đây là các căn bậc hai của 1. Theo @prop:qres-mod-n-count, đồng dư thức $x^2 \equiv 1 \pmod N$ có $(1 + 1)(1 + 1) = 4$ nghiệm, như @fig:rsac-square-roots cho thấy. Hai nghiệm trong số đó là $\pm 1$. Một căn thứ ba $x$ cho các nhân tử: $N$ chia hết $x^2 - 1 = (x - 1)(x + 1)$ nhưng không chia hết thừa số nào trong hai thừa số. Vậy $p$ chia hết một thừa số và $q$ chia hết thừa số kia, và $\gcd(x - 1, N)$ bằng $p$ hoặc $q$.

::: figure fig:rsac-square-roots {fig=c9-rsac-square-roots width=0.8}
Các phần tử khả nghịch theo môđun $N = 1019 \cdot 1013$, vẽ thành các điểm của tích hai vòng tròn, với $x \bmod p$ theo chiều ngang và $x \bmod q$ theo chiều dọc. Các cạnh đối diện được dán với nhau, nên bốn góc nằm gần nhau. Bốn căn bậc hai của 1 là $1 = (1, 1)$, $687826 = (1, -1)$, $344421 = (-1, 1)$ và $1032246 = (-1, -1)$. Mũi tên chỉ bước cuối của @ex:rsac-factor-from-d: bình phương của $695976 = (-1, 45)$ là $687826$.
:::

Ý tưởng của @alg:rsac-factor-from-d là phép kiểm tra Miller-Rabin (@alg:prt-miller-rabin), chạy với $ed - 1$ thay cho $N - 1$. Số $ed - 1$ là một bội của $\lambda_C(N)$, nên mọi phần tử khả nghịch $a$ đều có $a^{ed - 1} \equiv 1$. Lấy phần lẻ $t$ của $ed - 1$, rồi bình phương $a^t$ cho đến khi gặp 1. Số hạng đứng ngay trước số 1 đầu tiên là một căn bậc hai của 1.

::: algorithm alg:rsac-factor-from-d (Các nhân tử từ $e$ và $d$)
1. đầu vào: $N = pq$ với các số nguyên tố lẻ $p \ne q$, và $e, d$ thỏa mãn $ed \equiv 1 \pmod{\lambda_C(N)}$
2. viết $ed - 1 = 2^s t$ với $t$ lẻ
3. lặp lại:
4. $\quad$ chọn $a \leftarrow \{2, \ldots, N - 2\}$, và đặt $g := \gcd(a, N)$
5. $\quad$ nếu $g > 1$: trả về $g$ và $N/g$
6. $\quad$ đặt $x := a^t \bmod N$
7. $\quad$ với $i = 1, \ldots, s$:
8. $\quad\quad$ đặt $y := x^2 \bmod N$
9. $\quad\quad$ nếu $y = 1$ và $x \ne 1$ và $x \ne N - 1$: đặt $g := \gcd(x - 1, N)$ và trả về $g$ và $N/g$
10. $\quad\quad$ đặt $x := y$
:::

::: theorem thm:rsac-factor-from-d (Số mũ bí mật cho các nhân tử)
Cho $N = pq$ với các số nguyên tố lẻ $p \ne q$, và giả sử $ed \equiv 1 \pmod{\lambda_C(N)}$. Mỗi vòng lặp của @alg:rsac-factor-from-d trả về $p$ và $q$ với xác suất ít nhất là $\frac12$. Vậy số vòng lặp trung bình không vượt quá 2, và mỗi vòng lặp tốn nhiều nhất là $2 \log_2 (ed)$ phép nhân theo môđun $N$ và hai lần tính ước chung lớn nhất.
:::

::: proof
Nếu một vòng lặp trả về kết quả thì kết quả đó đúng. Ở bước 5, $g$ là một ước thực sự của $N$, nên $g$ bằng $p$ hoặc $q$. Ở bước 9, $x$ là một căn bậc hai của 1 khác $\pm 1$, và theo lập luận trước @fig:rsac-square-roots, $g$ bằng $p$ hoặc $q$.

Cho $a$ là một phần tử khả nghịch, vì nếu $a$ không khả nghịch thì bước 5 trả về kết quả. Đặt $x_i = a^{2^i t} \bmod N$ với $0 \le i \le s$. Các bước 6 đến 10 tính $x_0, x_1, \ldots$ và trả về kết quả tại chỉ số $i$ đầu tiên có $x_{i+1} = 1$, nếu $x_i \ne \pm 1$. Gọi $o_p$ là cấp của $a$ theo môđun $p$, và viết $o_p = 2^{u_p} w_p$ với $w_p$ lẻ. Định nghĩa $u_q$ theo cùng cách đó. Cấp $o_p$ chia hết $p - 1$, và $p - 1$ chia hết $2^s t$, nên $u_p \le s$ và $w_p \mid t$. Do đó $x_i \equiv 1 \pmod p$ khi và chỉ khi $o_p \mid 2^i t$, tức là khi và chỉ khi $i \ge u_p$. Điều tương tự đúng với $q$.

Trước hết, giả sử $u_p \ne u_q$, chẳng hạn $u_p < u_q$. Đặt $i = u_q - 1$. Khi đó $x_{i+1} \equiv 1$ theo môđun $p$ và theo môđun $q$, nên $x_{i+1} = 1$, và $i$ là chỉ số đầu tiên có tính chất này. Ngoài ra, $x_i \equiv 1 \pmod p$ và $x_i \not\equiv 1 \pmod q$. Vậy $x_i \ne 1$, và $x_i \ne N - 1$ vì $N - 1 \equiv -1 \not\equiv 1 \pmod p$. Vòng lặp trả về kết quả ở bước 9.

Bây giờ giả sử $u_p = u_q = u$. Nếu $u = 0$ thì $x_0 = 1$, và bước 9 không bao giờ gặp $x \ne 1$. Nếu $u \ge 1$ thì $x_{u-1}$ có cấp 2 theo môđun $p$. Theo @thm:ord-primitive-p, nhóm các phần tử khả nghịch theo môđun $p$ là nhóm cyclic, và một nhóm cyclic cấp chẵn có đúng một phần tử cấp 2, ở đây là $-1$. Vậy $x_{u-1} \equiv -1$ theo môđun $p$ và theo môđun $q$, và $x_{u-1} = N - 1$. Khi đó bước 9 không trả về kết quả. Vậy vòng lặp thành công khi và chỉ khi $u_p \ne u_q$.

Còn phải chặn $\Pr[u_p = u_q]$. Viết $p - 1 = 2^{s_p} m_p$ với $m_p$ lẻ, và gọi $g$ là một căn nguyên thủy theo môđun $p$. Phần tử khả nghịch $g^j$ có cấp $(p - 1)/\gcd(j, p - 1)$. Phần lũy thừa của 2 trong cấp này là $2^{s_p}$ khi $j$ lẻ, nên đúng một nửa số phần tử khả nghịch theo môđun $p$ có $u_p = s_p$. Các giá trị khác của $u_p$ gộp lại chiếm nửa còn lại, nên không có giá trị nào của $u_p$ có xác suất lớn hơn $\frac12$. Theo @thm:zn-crt-map, một phần tử khả nghịch phân phối đều theo môđun $N$ là một cặp gồm hai phần tử khả nghịch độc lập, phân phối đều theo môđun $p$ và theo môđun $q$. Vậy với mỗi giá trị cố định của $u_q$, xác suất để $u_p$ nhận giá trị này không vượt quá $\frac12$, và $\Pr[u_p = u_q] \le \frac12$. Bước 4 bỏ đi các phần tử khả nghịch $1$ và $N - 1$, và cả hai phần tử này đều có $u_p = u_q$. Nếu có $F \le \varphi(N)/2$ phần tử khả nghịch có $u_p = u_q$, thì một phần tử khả nghịch chọn ở bước 4 có tính chất này với xác suất $(F - 2)/(\varphi(N) - 2) \le \frac12$. Nếu $a$ không khả nghịch thì vòng lặp trả về kết quả ở bước 5.

Theo @prop:zn-power-cost, một vòng lặp tính $a^t$ bằng nhiều nhất là $2 \log_2 t$ phép nhân, rồi thực hiện nhiều nhất là $s$ phép bình phương. Vì $2 \log_2 t + s \le 2 \log_2 (ed)$, chi phí đúng như đã nêu. Các vòng lặp dùng những lựa chọn độc lập của $a$, nên số vòng lặp có phân phối hình học với trung bình không vượt quá 2.
:::

::: example ex:rsac-factor-from-d (Khóa mẫu cho các nhân tử của nó)
Với khóa mẫu, $ed - 1 = 515108 = 2^2 \cdot 128777$, nên $s = 2$ và $t = 128777$. Với $a = 2$, dãy các số là
$$ 2^{t} \bmod N = 695976, \qquad 695976^2 \bmod N = 687826, \qquad 687826^2 \bmod N = 1 . $$ {#eq:rsac-chain}
Vậy $x = 687826$ là một căn bậc hai của 1 khác $\pm 1$, và ta có $\gcd(687825, N) = 1019$, $\gcd(687827, N) = 1013$. Cơ số $a = 6$ cho $6^t \bmod N = 344421$ rồi cho 1, và $\gcd(344420, N) = 1013$. Cơ số $a = 13$ thất bại: $13^t \equiv -1$. Cơ số $a = 14$ cũng thất bại, với $14^t \equiv 1$. Ở đây $p - 1 = 2 \cdot 509$ và $q - 1 = 2^2 \cdot 253$, nên $u_p$ bằng 0 hoặc 1, mỗi giá trị với xác suất $\frac12$, và $u_q$ bằng 0, 1 hoặc 2 với các xác suất $\frac14, \frac14, \frac12$. Các vòng lặp thất bại với xác suất $\frac12 \cdot \frac14 + \frac12 \cdot \frac14 = \frac14$, và phép đếm trên cả $1030216$ phần tử khả nghịch cho đúng $257554$ lần thất bại, tức là một phần tư.
:::

T1 để lại cùng sự kiện này làm bài tập (@exr:prt-order-factor). Chứng minh ở trên cũng cho các nhân tử từ mọi bội của $\lambda_C(N)$, chẳng hạn $\varphi(N)$, và @exr:rsac-phi-factoring tìm các nhân tử từ $N$ và $\varphi(N)$ theo một cách nhanh hơn. Vậy một người dùng biết $d$ của một môđun thì biết các nhân tử. Hai người dùng không bao giờ được dùng chung một môđun, kể cả với các số mũ khác nhau. @exr:rsac-common-modulus chỉ ra một mối nguy thứ hai của một môđun dùng chung, và mối nguy này thậm chí không cần $d$.

::: pitfall pit:rsac-key-reuse (Một số mũ mới không phải là một khóa mới)
Khi một số mũ bí mật có thể đã bị lộ, việc đổi $e$ và $d$ với cùng $N$ không giúp được gì. Theo @thm:rsac-factor-from-d, số $d$ cũ cho $p$ và $q$, rồi cho mọi số $d$ mới. Một khóa mới cần các số nguyên tố mới.
:::

::: check chk:rsac-assumption
1. Tìm $\lambda_C(N)$ và nghịch đảo của $e = 3$ theo môđun $\lambda_C(N)$ với $N = 11 \cdot 23$. Nghịch đảo này có giống nghịch đảo theo môđun $\varphi(N)$ không?
2. Vì sao @alg:rsac-factor-from-d luôn thất bại với $a = N - 1$?
3. Môđun $N = 3 \cdot 5 \cdot 7$ có bao nhiêu căn bậc hai của 1? Nêu hai căn khác $\pm 1$.
:::
