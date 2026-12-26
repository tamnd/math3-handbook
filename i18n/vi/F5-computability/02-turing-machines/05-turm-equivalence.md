---
title: Máy Turing và máy thanh ghi
source: content/F5-computability/02-turing-machines/05-turm-equivalence.md
source_hash: "fcd56887"
translator: agent
reviewed_by: ""
---

Chương 1 và chương này cho hai định nghĩa của một hàm tính được, và chúng trông khác nhau. Một máy thanh ghi có vài ô chứa các số có độ lớn bất kỳ, còn một máy Turing có số ô không bị chặn, chứa các ký hiệu lấy từ một tập hữu hạn cố định. Mục này chỉ ra rằng mỗi máy mô phỏng được máy kia, nên hai định nghĩa cho cùng các hàm bộ phận. Nó kết thúc bằng một kết quả mạnh hơn của Minsky: hai thanh ghi là đủ.

## Các thanh ghi trên một băng

Một máy Turing giữ các thanh ghi $R_0, \dots, R_m$ của một chương trình trong hệ đơn phân, khối này sau khối kia, với một dấu phân cách $\#$ sau mỗi khối và một dấu $\$$ ở đầu bên trái, như trong @fig:turm-regm-on-tape:
$$ \$\ 1^{r_0}\ \#\ 1^{r_1}\ \#\ \cdots\ \#\ 1^{r_m}\ \# . $$ {#eq:turm-registers}
Băng là $\$111\#11\#\#1\#$ cho các thanh ghi $3, 2, 0, 1$. Một thanh ghi chứa $0$ là một khối rỗng, hai dấu phân cách cạnh nhau.

::: figure fig:turm-regm-on-tape {fig=f5-turm-regm-on-tape width=1.0}
Các thanh ghi $R_0 = 3$, $R_1 = 2$, $R_2 = 0$ và $R_3 = 1$ trên một băng, trong hệ đơn phân giữa các dấu phân cách. Ở dưới, băng sau $\mathrm{inc}(2)$: một số $1$ được chèn vào ở đầu khối của $R_2$, được tô bóng, và mọi ô bên phải nó dịch sang phải một chỗ.
:::

::: algorithm alg:turm-from-regm (Dịch một chương trình thanh ghi thành một máy Turing)
1. đầu vào: một chương trình $P = I_1, \dots, I_n$ cho các hàm $k$ biến, nêu tên các thanh ghi $R_0, \dots, R_m$
2. chuẩn bị: trên $1^{x_1} \sqcup \cdots \sqcup 1^{x_k}$, viết $\#$ lên mỗi ký hiệu trống giữa các khối và sau khối cuối cùng. Thêm $\#$ cho các thanh ghi $R_{k + 1}, \dots, R_m$. Đi ngược lại và viết $\#\$$ ở bên trái, khối rỗng của $R_0$; chuyển sang trạng thái của $I_1$ trên ô bên phải $\$$
3. $\mathrm{inc}(r)$: đi qua $r$ dấu phân cách; viết $1$ lên ô đầu tiên của khối của $R_r$ và dịch phần còn lại của băng sang phải một ô, mang một ký hiệu trong trạng thái. Đi ngược lại tới $\$$ và chuyển sang trạng thái của lệnh tiếp theo
4. $\mathrm{dec}(r, j)$: đi qua $r$ dấu phân cách. Trên một $\#$ thì khối rỗng, nên đi ngược lại và chuyển sang trạng thái của $I_j$. Trên một $1$ thì đánh dấu nó là $X$ và đi ngược lại tới $\$$. Dịch băng từ $\$$ tới dấu đánh dấu sang phải một ô, việc này xóa số $1$, và chuyển sang trạng thái của lệnh tiếp theo
5. $\mathrm{halt}$, hoặc một số nằm ngoài $1, \dots, n$: xóa mọi khối trừ khối của $R_0$, xóa $\$$ và các dấu phân cách, và dừng trên số $1$ đầu tiên của $R_0$
:::

::: theorem thm:turm-simulates-regm (Một máy Turing mô phỏng một máy thanh ghi) {lean="none: chứng minh dựng một phép mô phỏng máy này bằng máy khác, và chứng minh này dài"}
Với mọi chương trình $P$ và mọi $k$, máy $M_P$ của @alg:turm-from-regm tính hàm bộ phận $\varphi^{(k)}_P$ của $k$ biến mà $P$ tính. Vậy mọi hàm bộ phận tính được đều tính được bằng máy Turing.
:::

::: proof
Gọi một cấu hình của $M_P$ là *khớp* với cấu hình $(\ell; r_0, \dots, r_m)$ của $P$ nếu băng chứa @eq:turm-registers và không gì khác. Trạng thái của nó phải là trạng thái bắt đầu $I_\ell$, với đầu đọc trên ô bên phải $\$$. Sau phần chuẩn bị, $M_P$ khớp với lúc bắt đầu $(1; 0, x_1, \dots, x_k, 0, \dots, 0)$ của lần chạy của $P$.

Giả sử $M_P$ khớp với $c$, và $c$ không là cấu hình dừng. Nếu $I_\ell = \mathrm{inc}(r)$, các trạng thái đếm các dấu phân cách dừng lại trên ô đầu tiên của khối của $R_r$. Phép dịch viết $1$ vào đó và dịch mọi ký hiệu phía sau sang phải một ô, nên khối của $R_r$ có thêm một số $1$ và các khối khác giữ nguyên độ dài. Lần đi ngược lại dừng trên $\$$ và máy chuyển sang trạng thái của $I_{\ell + 1}$: nó khớp với cấu hình tiếp theo $c'$. Nếu $I_\ell = \mathrm{dec}(r, j)$ và $r_r = 0$, máy thấy $\#$ ở chỗ khối của $R_r$ bắt đầu, và chuyển sang trạng thái của $I_j$ với băng không đổi. Nếu $r_r > 0$, nó đánh dấu một số $1$ của khối, và phép dịch đưa $\$$ và mọi ô cho tới dấu đánh dấu sang phải một ô. Ô được đánh dấu nhận ký hiệu ở bên trái nó, và khối mất một số $1$. Mỗi trường hợp mất hữu hạn bước, nên bằng quy nạp, $M_P$ đi qua các cấu hình khớp với $c_0, c_1, c_2, \dots$.

Nếu lần chạy của $P$ dừng với $r_0$ trong $R_0$, thì $M_P$ tới phần dọn dẹp và dừng với $1^{r_0}$ dưới đầu đọc và mọi ô khác trống. Nếu lần chạy của $P$ là vô hạn, thì lần chạy của $M_P$ cũng vậy. Đây là @def:turm-computable.
:::

Hàm Go `FromRegm` thực hiện @alg:turm-from-regm. Trên Add, nó dựng một máy với $56$ trạng thái và $140$ hàng, máy này dừng trên $111 \sqcup 11$ sau $328$ bước với $11111$. Phép thử `TestFromRegm` dịch mười hai chương trình của Chương 1, trong đó có Mult, Div, Rem và hai phần của phép tách cặp. Nó kiểm tra mọi đầu vào tới một cận. Hai trong mười hai chương trình, Loop và HaltsIfEven, có các lần chạy không phải lúc nào cũng dừng. Mỗi lệnh tốn số bước cỡ độ dài của băng, nên phép mô phỏng chậm, nhưng tốc độ của nó không quan trọng ở đây.

## Một băng trong hai số

Ngược lại, một máy thanh ghi có thể giữ băng của một máy Turing. Đánh số bảng chữ cái băng thành $\Gamma = \{ \gamma_0, \gamma_1, \dots, \gamma_{d - 1} \}$ với $\gamma_0 = \sqcup$ và $d \ge 2$, và đọc mỗi ký hiệu như chữ số của chỉ số của nó. Cắt băng tại đầu đọc. Các ô từ đầu đọc sang phải, đọc ra phía ngoài, là các chữ số trong cơ số $d$ của một số $R$, chữ số thấp nhất ở dưới đầu đọc. Các ô bên trái đầu đọc, đọc ra phía ngoài, là các chữ số của một số $L$. Vì mọi ô trừ hữu hạn ô đều trống, $L$ và $R$ là các số tự nhiên.

Đầu đọc đọc chữ số $a = R \bmod d$. Viết chữ số $b$ đổi $R$ thành $R - a + b$. Một bước sang phải đưa chữ số dưới đầu đọc sang nửa bên trái, và một bước sang trái đưa chữ số đầu tiên của nửa bên trái vào dưới đầu đọc:
$$ \begin{aligned} &\text{sang phải:}\quad L' = dL + b,\quad R' = \Bigl\lfloor \frac{R - a + b}{d} \Bigr\rfloor ; \\ &\text{sang trái:}\quad L' = \Bigl\lfloor \frac{L}{d} \Bigr\rfloor,\quad R' = d\,(R - a + b) + (L \bmod d) . \end{aligned} $$ {#eq:turm-move-numbers}
@fig:turm-tape-as-numbers thực hiện một bước sang phải trong cơ số $3$.

::: figure fig:turm-tape-as-numbers {fig=f5-turm-tape-as-numbers width=1.0}
Băng dưới dạng hai số trong cơ số $3$, với ký hiệu trống là chữ số $0$. Ở trên, các ô $1, 2$ bên trái đầu đọc cho $L = 2 + 1 \cdot 3 = 5$, và các ô $1, 0, 2$ từ đầu đọc trở đi cho $R = 1 + 0 \cdot 3 + 2 \cdot 9 = 19$, và đầu đọc đọc $19 \bmod 3 = 1$. Máy viết $2$ và dịch sang phải. Ở dưới, $L' = 3 \cdot 5 + 2 = 17$ và $R' = (19 - 1 + 2) \operatorname{div} 3 = 6$.
:::

::: theorem thm:turm-regm-simulates (Một máy thanh ghi mô phỏng một máy Turing) {lean="none: chứng minh dựng một phép mô phỏng máy này bằng máy khác, và chứng minh này dài"}
Với mọi máy Turing $M$ tính một hàm bộ phận $f \colon \mathbb{N}^k \rightharpoonup \mathbb{N}$, có một chương trình thanh ghi tính $f$. Vậy mọi hàm bộ phận tính được bằng máy Turing đều tính được.
:::

::: proof
Ta viết một chương trình macro, mà @prop:rgm-macro biến thành một chương trình. Nó giữ $L$ và $R$ trong hai thanh ghi, và trạng thái của $M$ trong số thứ tự của dòng mà nó đang ở. Phép nhân và phép chia cho hằng số $d$ là tính được theo @prop:rgm-mult và @prop:rgm-div, và số dư $x - d \lfloor x / d \rfloor$ cũng vậy, nên các công thức @eq:turm-move-numbers là các dòng của một chương trình macro.

1. *Đầu vào.* Từ $x_1, \dots, x_k$, chương trình tính $R$, số có các chữ số là các chữ số của $1^{x_1} \sqcup \cdots \sqcup 1^{x_k}$, với $1$ là chữ số của ký hiệu $1$. Đi từ $x_k$ xuống $x_1$, nó nhân $R$ với $d$ rồi cộng $1$, $x_i$ lần, và nó nhân với $d$ một lần giữa hai khối, cho ký hiệu trống. Nó đặt $L = 0$.
2. *Một bước.* Với mỗi trạng thái $q$ có một khối các dòng. Nó tính $a = R \bmod d$ và đi, bằng một phép thử $a$ với $0, 1, \dots, d - 1$, tới một khối cho cặp $(q, a)$. Nếu $\delta(q, a) = (b, D, p)$, khối đó tính @eq:turm-move-numbers cho $b$ và $D$ và đi tới khối của $p$. Nếu $\delta(q, a)$ không xác định, nó đi tới phần đầu ra.
3. *Đầu ra.* Khi $M$ dừng với $1^y$ từ đầu đọc trở đi và mọi ô khác trống, các chữ số của $R$ là $y$ chữ số một rồi đến các chữ số không. Chương trình đếm các chữ số $1$ ở phần thấp của $R$, mỗi lần chia cho $d$, và dừng với $y$ trong $R_0$.

Xét lúc chương trình đi vào khối của một trạng thái lần thứ $(t+1)$ tính trên toàn bộ lần chạy. Bằng quy nạp theo $t$, khi đó $L$ và $R$ là hai nửa của băng của $M$ sau $t$ bước, và trạng thái đó là trạng thái của $M$. Vậy chương trình dừng đúng khi $M$ dừng, với $f(x_1, \dots, x_k)$ trong $R_0$.
:::

::: theorem thm:turm-equivalence (Máy Turing và máy thanh ghi trùng khớp) {lean="none: chứng minh cần hai phép mô phỏng, mà thư viện này chưa phát biểu"}
Một hàm bộ phận $f \colon \mathbb{N}^k \rightharpoonup \mathbb{N}$ là tính được bằng máy Turing khi và chỉ khi nó tính được theo nghĩa của @def:rgm-computable.
:::

::: proof
@thm:turm-simulates-regm cho một chiều và @thm:turm-regm-simulates cho chiều kia.
:::

Điều tương tự đúng với các hàm trên các từ. Một từ trên $\Sigma$ là một số theo hệ cơ số song ánh của @prop:rgm-strings, và cả hai máy đều chuyển đổi được giữa hai dạng. Từ nay “tính được” có nghĩa là theo một trong hai cách, và tập sách dùng máy nào làm cho lập luận ngắn hơn.

## Hai thanh ghi là đủ

Chương trình của @thm:turm-regm-simulates dùng một số cố định các thanh ghi, bất kể đầu vào. Minsky đã chỉ ra rằng hai thanh ghi là đủ, nếu đầu vào và đầu ra được mã hóa [@minsky1961].

::: proposition prop:turm-two-counters (Hai thanh ghi là đủ) {lean="none: chứng minh mã hóa các thanh ghi vào một số và mô phỏng máy, và chứng minh này dài"}
Với mọi hàm bộ phận tính được $f \colon \mathbb{N} \rightharpoonup \mathbb{N}$, có một chương trình có tính chất sau. Nó chỉ nêu tên $R_0$, $R_1$ và một thanh ghi $z$ cho goto mà nó không bao giờ tăng, và lần chạy của nó trên đầu vào $2^x$ dừng đúng khi $f(x) \downarrow$, khi đó với $2^{f(x)}$ trong $R_0$.
:::

Ta phác thảo chứng minh. Cho $P$ tính $f$ với các thanh ghi $R_0, \dots, R_m$, và cho $p_0 = 2$, $p_1 = 3$, $p_2 = 5$, ... là các số nguyên tố. Chương trình hai thanh ghi giữ số $N = p_0^{r_0} p_1^{r_1} \cdots p_m^{r_m}$ trong một thanh ghi, và dùng thanh ghi kia làm nháp. $\mathrm{inc}(i)$ nhân $N$ với $p_i$: nó chuyển $N$ sang thanh ghi nháp, cộng $p_i$ vào đó cho mỗi đơn vị nó lấy đi. $\mathrm{dec}(i, j)$ kiểm tra xem $p_i$ có chia hết $N$ không: nó chuyển $N$ sang thanh ghi nháp trong khi chia cho $p_i$, và giữ số dư trong dòng mà nó đang ở, việc này chỉ cần $p_i$ dòng. Nếu số dư là $0$, thương là $N / p_i$; trong trường hợp ngược lại, nó nhân trở lại, cộng thêm số dư, và nhảy. Lúc bắt đầu, chương trình biến $2^x$ thành $3^x$, mã của $r_1 = x$, và ở cuối nó biến mã của các thanh ghi cuối cùng thành $2^{r_0}$. @exr:turm-minsky yêu cầu các chi tiết. Việc mã hóa là quan trọng: một chương trình với hai thanh ghi bắt đầu từ chính $x$ thì yếu hơn nhiều. Tập sách không dùng lại dạng hai thanh ghi, nhưng nó cho thấy một máy cần ít đến thế nào.

::: check chk:turm-equivalence
1. Viết băng @eq:turm-registers cho các thanh ghi $R_0 = 0$, $R_1 = 2$, $R_2 = 1$. Nó là gì sau $\mathrm{dec}(1, j)$?
2. Trong cơ số $3$, với $L = 5$ và $R = 19$ như trong @fig:turm-tape-as-numbers, máy viết $0$ và dịch sang trái. Tính $L'$ và $R'$ theo @eq:turm-move-numbers, và kiểm tra chúng trên băng.
3. Chương trình hai thanh ghi giữ mã $N$ nào cho các thanh ghi $r_0 = 1$, $r_1 = 0$, $r_2 = 2$? $N$ là bao nhiêu sau $\mathrm{inc}(1)$?
:::
