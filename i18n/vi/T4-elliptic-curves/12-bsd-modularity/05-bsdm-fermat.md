---
title: "Định lý modula và Fermat"
source: content/T4-elliptic-curves/12-bsd-modularity/05-bsdm-fermat.md
source_hash: "c374dd74"
translator: agent
reviewed_by: ""
---

Mục 12.4 ghép một đường cong với một dạng cusp. Mục này phát biểu rằng mọi đường cong đều có dạng của nó, và theo dõi chứng minh định lý lớn Fermat được xây dựng trên điều đó.

## Định lý modula

Nhóm $\Gamma_0(N)$ tác động lên $\mathbb{H}$, và thương $\Gamma_0(N)\backslash\mathbb{H}$, sau khi thêm các cusp của nó, là một mặt Riemann compact. Đó là đường cong modula $X_0(N)$, xác định trên $\mathbb{Q}$, và giống của nó là $\dim S_2(\Gamma_0(N))$. Vậy $X_0(11)$ có giống 1, và nó là một đường cong eliptic đẳng giống với 11a3 [@cremona1997].

::: theorem thm:bsdm-modularity (Định lý modula)
Cho $E$ là một đường cong eliptic trên $\mathbb{Q}$ có độ dẫn $N$. Khi đó có một dạng mới $f = \sum b_n q^n$ trong $S_2(\Gamma_0(N))$ với $b_n = a_n$ với mọi $n \ge 1$. Vậy $L(E, s) = L(f, s)$, và có một ánh xạ không hằng từ $X_0(N)$ lên $E$ xác định trên $\mathbb{Q}$.
:::

Ta phát biểu **định lý modula** mà không chứng minh. Taniyama đặt ra một dạng của câu hỏi này năm 1955, và Shimura làm cho nó chính xác. Năm 1967, Weil chứng minh rằng các phương trình hàm của $L(E, s)$ và của các dạng xoắn của nó kéo theo tính modula, với độ dẫn là mức [@weil1967].

Wiles chứng minh định lý cho các đường cong nửa ổn định năm 1995 [@wiles1995], với một bước được hoàn tất chung với Taylor [@taylorwiles1995]. Breuil, Conrad, Diamond và Taylor mở rộng chứng minh cho mọi đường cong trên $\mathbb{Q}$ năm 2001 [@breuil2001]. Theo Mục 12.4, định lý kéo theo @thm:bsdm-continuation.

## Đường cong Frey

Theo @prop:dio-flt4 và nhận xét sau @def:dio-flt, định lý lớn Fermat quy về số mũ 4 và các số nguyên tố lẻ. Euler xử lý $p = 3$ [@euler1770], với một lỗ hổng có thể lấp được, như T1 giải thích. Vậy cho $p \ge 5$ là số nguyên tố, và giả sử
$$ a^p + b^p = c^p $$ {#eq:bsdm-fermat}
với các số nguyên khác không $a$, $b$, $c$. Ta có thể chia cho một ước chung và giả sử $\gcd(a, b, c) = 1$. Một số nguyên tố chia hết hai trong ba số thì chia hết số thứ ba, nên chúng đôi một nguyên tố cùng nhau. Đúng một trong ba số là chẵn, vì tổng của hai số lẻ là số chẵn.

Vì $p$ lẻ, @eq:bsdm-fermat có dạng $a^p + b^p + (-c)^p = 0$, đối xứng theo $a$, $b$, $-c$ và không đổi khi cả ba đổi dấu. Hoán vị, ta có thể lấy $b$ chẵn. Đổi mọi dấu nếu cần, ta có thể lấy $a \equiv 3 \pmod 4$. Đặt
$$ A = a^p , \qquad B = b^p , \qquad C = c^p , \qquad A + B = C . $$
Với $a$ lẻ ta có $a^2 \equiv 1 \pmod 8$, nên $A = a^p \equiv a \equiv 3 \pmod 4$. Và $2^5 \mid B$, vì $b$ chẵn và $p \ge 5$. Ta gọi các nghiệm này là các nghiệm chuẩn hóa.

Frey gợi ý rằng một nghiệm sẽ cho một đường cong eliptic có những tính chất kỳ lạ [@frey1986]. Ta gọi đường cong sau đây là **đường cong Frey** của nghiệm:
$$ E_{A, B} : \ y^2 = x(x - A)(x + B) = x^3 + (B - A)x^2 - ABx . $$ {#eq:bsdm-frey}
Các nghiệm $0$, $A$ và $-B$ của nó cách nhau $A$, $B$ và $C$ (@fig:bsdm-frey), đều là các lũy thừa bậc $p$, nên biệt thức gần như là một lũy thừa bậc $2p$.

::: figure fig:bsdm-frey {fig=t4-bsdm-frey width=0.85}
Đa thức bậc ba $x(x - A)(x + B)$ với các giá trị minh họa $A = 3$, $B = 5$, cùng các nghiệm $-B$, $0$, $A$ của nó trên trục $x$. Ba khoảng cách giữa các nghiệm là $B$, $A$ và $A + B = C$. Với một nghiệm của $a^p + b^p = c^p$, mỗi khoảng cách là một lũy thừa bậc $p$.
:::

::: proposition prop:bsdm-frey-discriminant (Đường cong Frey)
Cho $(a, b, c)$ là một nghiệm chuẩn hóa của @eq:bsdm-fermat với $p \ge 5$, và cho $E_{A, B}$ là đường cong Frey của nó.

(a) Phương trình @eq:bsdm-frey có $\Delta = 16(ABC)^2 = 16(abc)^{2p}$ và $c_4 = 16(A^2 + AB + B^2)$.

(b) Cho $q$ là một số nguyên tố lẻ. Nếu $q \nmid abc$, thì $E_{A, B}$ có rút gọn tốt tại $q$. Nếu $q \mid abc$, thì @eq:bsdm-frey tối tiểu tại $q$ và $E_{A, B}$ có rút gọn nhân tại đó.

(c) $E_{A, B}$ có rút gọn nhân tại 2. Vậy nó nửa ổn định, và độ dẫn của nó là tích các số nguyên tố chia hết $abc$.
:::

::: proof
(a) Với $y^2 = (x - e_1)(x - e_2)(x - e_3)$, biệt thức là $16\prod_{i < j}(e_i - e_j)^2$, theo @sec:glaw-weierstrass. Với các hiệu $A$, $B$, $C$, ta được $16(ABC)^2$. Các hệ số là $a_2 = B - A$ và $a_4 = -AB$, nên $b_2 = 4(B - A)$, $b_4 = -2AB$ và
$$ c_4 = b_2^2 - 24b_4 = 16(B - A)^2 + 48AB = 16(A^2 + AB + B^2) . $$

(b) Nếu $q \nmid abc$ thì $q \nmid \Delta$, và rút gọn là tốt. Cho $q \mid abc$. Vì $a$, $b$, $c$ đôi một nguyên tố cùng nhau, $q$ chia hết đúng một trong $A$, $B$, $C$. Nếu $q \mid A$, thì $A^2 + AB + B^2 \equiv B^2 \not\equiv 0$. Nếu $q \mid B$, nó $\equiv A^2 \not\equiv 0$. Nếu $q \mid C$, thì $B \equiv -A$ và nó $\equiv A^2 - A^2 + A^2 = A^2 \not\equiv 0$. Vậy $q \nmid c_4$. Một phép đổi biến với $u = q$ sẽ chia $c_4$ cho $q^4$, nên phương trình tối tiểu tại $q$. Vì $q \mid \Delta$ và $q \nmid c_4$, rút gọn là rút gọn nhân.

(c) Điều này cần một phép đổi biến tại 2, mà @exr:bsdm-frey-two thực hiện. Khi có (c), mọi số nguyên tố có rút gọn xấu đều chia hết $\Delta$ nên chia hết $abc$, và mỗi số đó có $f_q = 1$.
:::

Vậy $E_{A, B}$ có độ dẫn nhỏ và biệt thức gần một lũy thừa bậc $2p$. Sự căng thẳng này là động lực của chứng minh.

## Định lý Ribet

Nhóm Galois của $\overline{\mathbb{Q}}/\mathbb{Q}$ tác động lên phần $p$-xoắn $E[p] \cong (\mathbb{Z}/p\mathbb{Z})^2$ qua $\mathrm{GL}_2(\mathbb{Z}/p\mathbb{Z})$, rút gọn theo môđun $p$ của biểu diễn của @prop:isog-galois-gl2. Với một đường cong modula, tác động này đến từ dạng mới của nó, và Serre phỏng đoán rằng nó đến từ một dạng có mức đọc được từ chính tác động đó [@serre1987]. Với đường cong Frey, mỗi $q \mid abc$ lẻ có $v_q(\Delta) = 2p\,v_q(abc)$, một bội của $p$. Khi đó tác động trên $E[p]$ không thấy $q$, nên $q$ phải rời khỏi mức [@serre1987]. Tại 2, biệt thức tối tiểu có định giá $2p\,v_2(b) - 8$, không chia hết cho $p$, nên 2 vẫn ở lại. Ribet chứng minh trường hợp mà Fermat cần [@ribet1990].

::: theorem thm:bsdm-ribet (Ribet)
Cho $p \ge 5$ là số nguyên tố, và cho $E_{A, B}$ là đường cong Frey của một nghiệm chuẩn hóa của @eq:bsdm-fermat. Nếu $E_{A, B}$ là modula, thì $S_2(\Gamma_0(2))$ chứa một dạng cusp khác không.
:::

Ta phát biểu định lý mà không chứng minh. Chứng minh của nó cần tác động trên $E[p]$ là bất khả quy, và với các đường cong Frey điều này suy ra từ công trình của Mazur về đẳng giống [@mazur1977], như Ribet giải thích [@ribet1990].

## Định lý lớn Fermat

::: theorem thm:bsdm-flt (Định lý lớn Fermat)
Với mọi số nguyên $n \ge 3$, phương trình $x^n + y^n = z^n$ không có nghiệm nguyên dương.
:::

::: proof
Mọi $n \ge 3$ đều chia hết cho 4 hoặc cho một số nguyên tố lẻ $p$, và một nghiệm với $n$ cho một nghiệm với ước đó, như trong T1. Số mũ 4 là @prop:dio-flt4, và $p = 3$ là trường hợp của Euler [@euler1770]. Cho $p \ge 5$ và giả sử $x^p + y^p = z^p$ với các số nguyên dương. Khi đó các bước ở trên cho một nghiệm chuẩn hóa $(a, b, c)$ và đường cong Frey $E_{A, B}$ của nó. Theo @prop:bsdm-frey-discriminant, nó nửa ổn định. Theo @thm:bsdm-modularity, trong trường hợp nửa ổn định của Wiles và Taylor-Wiles, nó là modula. Theo @thm:bsdm-ribet, có một dạng khác không trong $S_2(\Gamma_0(2))$. Điều này mâu thuẫn với @eq:bsdm-small-levels. Vậy không có nghiệm nào.
:::

Chứng minh trích dẫn trường hợp $p = 3$, @thm:bsdm-modularity, @thm:bsdm-ribet và @eq:bsdm-small-levels. Nó để phần (c) của @prop:bsdm-frey-discriminant và các bước quy về cho @exr:bsdm-frey-two và @exr:bsdm-deduce-flt. @fig:bsdm-proof-map vẽ chuỗi lập luận.

::: figure fig:bsdm-proof-map {fig=t4-bsdm-proof-map width=0.95}
Chứng minh định lý lớn Fermat với $p \ge 5$ như một chuỗi năm ô. Một nghiệm của $a^p + b^p = c^p$ cho đường cong Frey, đường cong này nửa ổn định với biệt thức $16(abc)^{2p}$. Wiles và Taylor-Wiles làm cho nó modula với mức $N = \prod_{q \mid abc} q$. Ribet, theo Serre, hạ mức xuống 2. Không gian $S_2(\Gamma_0(2))$ bằng 0, một mâu thuẫn.
:::

::: check chk:bsdm-fermat
1. Với các giá trị minh họa $A = 3$, $B = 5$ của @fig:bsdm-frey, hãy tính $\Delta$ và $c_4$ của @eq:bsdm-frey.
2. Vì sao $2 \mid abc$ luôn đúng với một nghiệm có $\gcd(a, b, c) = 1$?
3. Chứng minh sẽ cần gì nếu $S_2(\Gamma_0(2))$ không bằng không?
:::
