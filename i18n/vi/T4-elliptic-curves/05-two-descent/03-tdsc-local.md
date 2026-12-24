---
title: Các phép thử địa phương
source: content/T4-elliptic-curves/05-two-descent/03-tdsc-local.md
source_hash: "ecd45e31"
translator: agent
reviewed_by: ""
---

Một điểm hữu tỉ của $C_{d_1, d_2}$ cũng là một điểm thực, và là một điểm trên mỗi trường $\mathbb{Q}_p$ các số $p$-adic. Vậy một phủ không có điểm thực, hoặc không có điểm trên một $\mathbb{Q}_p$ nào đó, thì không có điểm hữu tỉ. Các phép thử này là những phép tính hữu hạn, và chúng loại được phần lớn các ứng viên.

## Các phủ giải được địa phương

::: definition def:tdsc-locally-soluble (Giải được địa phương)
Một đường cong cho bởi các phương trình đa thức với hệ số hữu tỉ là **giải được địa phương** nếu nó có một điểm trên $\mathbb{R}$ và một điểm trên $\mathbb{Q}_p$ với mọi số nguyên tố $p$.
:::

Các chứng minh của @thm:tdsc-descent-hom và @prop:tdsc-covering-point chỉ dùng các phép toán của trường. Vậy chúng đúng trên $\mathbb{R}$ và trên $\mathbb{Q}_p$. Phủ $C_{d_1, d_2}$ có một điểm trên $K = \mathbb{R}$ hoặc $K = \mathbb{Q}_p$ đúng khi $(d_1, d_2)$ nằm trong $\delta(E(K))$, ảnh của ánh xạ xuống thang trên $K$. Mỗi ảnh như vậy là một nhóm.

## Phép thử thực

Trên $\mathbb{R}$ một lớp là một dấu, nên phép thử thực đòi một điểm thực $x$ với dấu của $x - e_1$ và $x - e_2$ cho bởi $d_1$ và $d_2$. Lấy đường cong $E_n : y^2 = x^3 - n^2x$ với $n > 0$, $e_1 = 0$, $e_2 = n$ và $e_3 = -n$. Các điểm thực của nó có $x \geq n$, trên nhánh, hoặc $-n \leq x \leq 0$, trên hình bầu dục, vì $f(x) = x(x - n)(x + n) \geq 0$ đúng ở đó. Trên nhánh $x > 0$ và $x - n \geq 0$, nên các dấu là $(+, +)$, và $\delta(T_2) = (n, 2n^2)$ cũng dương. Trên hình bầu dục $x \leq 0$ và $x - n < 0$, nên các dấu là $(-, -)$, như tại $T_1$ và $T_3$.

Vậy $C_{d_1, d_2}$ có một điểm thực đúng khi $d_1d_2 > 0$. Điều này loại ngay một nửa số ứng viên của $E_n$. @fig:tdsc-real-test cho thấy vì sao nửa này thất bại. Với các dấu $(+, -)$ hoặc $(-, +)$, ba điều kiện trên $x - e_1$, $x - e_2$ và $x - e_3$ đòi $x$ nằm trong một tập rỗng.

::: figure fig:tdsc-real-test {fig=t4-tdsc-real-test width=0.95}
Phép thử thực trên $y^2 = x^3 - 36x$. Phía trên: hình bầu dục trên $[-6, 0]$ và nhánh trên $[6, \infty)$. Phía dưới: với mỗi cặp dấu $(d_1, d_2)$, tập các số thực $x$ mà tại đó $x$, $x - 6$ và $x + 6$ có dấu của $d_1$, $d_2$ và $d_1d_2$. Cặp $(+, +)$ cho $x > 6$, dưới nhánh, và $(-, -)$ cho $-6 < x < 0$, dưới hình bầu dục. Các cặp $(+, -)$ và $(-, +)$ cho tập rỗng, nên các phủ của chúng không có điểm thực.
:::

## Bình phương trong các số $p$-adic

Ta dùng bốn sự kiện về $\mathbb{Q}_p$ [@gouvea1997, Chapter 3]. Định giá $v_p$ mở rộng lên $\mathbb{Q}_p$, với $v_p(\xi\eta) = v_p(\xi) + v_p(\eta)$. Các số nguyên $p$-adic $\mathbb{Z}_p$ là các $\xi$ với $v_p(\xi) \geq 0$, và các đơn vị $\mathbb{Z}_p^\times$ là các $\xi$ với $v_p(\xi) = 0$. Mọi $\xi \neq 0$ có dạng $p^k\epsilon$ với $k = v_p(\xi)$ và $\epsilon$ là một đơn vị. Phép rút gọn modulo $p^j$ là một đồng cấu vành $\mathbb{Z}_p \to \mathbb{Z}/p^j\mathbb{Z}$, với hạt nhân $p^j\mathbb{Z}_p$.

::: proposition prop:tdsc-local-test (Bình phương trong $\mathbb{Q}_p$)
Cho $\xi = p^k\epsilon$ với $\epsilon \in \mathbb{Z}_p^\times$.

1. Nếu $p$ lẻ, $\xi$ là một bình phương trong $\mathbb{Q}_p$ khi và chỉ khi $k$ chẵn và $\epsilon$ là một bình phương modulo $p$.
2. Nếu $p = 2$, $\xi$ là một bình phương trong $\mathbb{Q}_2$ khi và chỉ khi $k$ chẵn và $\epsilon \equiv 1 \pmod 8$.

Vậy $\mathbb{Q}_p^\times/\mathbb{Q}_p^{\times 2}$ có bốn phần tử khi $p$ lẻ và tám phần tử khi $p = 2$.
:::

::: proof
Nếu $\xi = \eta^2$ thì $k = 2v_p(\eta)$ chẵn, và $\epsilon$ là bình phương của đơn vị $\eta/p^{k/2}$. Rút gọn modulo $p$, hoặc modulo 8, cho thấy $\epsilon$ là một bình phương ở đó. Một bình phương lẻ đồng dư $1$ modulo 8 theo @prop:qres-mod-2k.

Ngược lại, cho $k$ chẵn. Chỉ cần tìm một căn bậc hai của $\epsilon$. Với $p$ lẻ, cho $a$ là một số nguyên với $a^2 \equiv \epsilon \pmod p$. Áp dụng @thm:zn-hensel cho $X^2 - c_j$, trong đó $c_j$ là một số nguyên với $c_j \equiv \epsilon \pmod{p^j}$. Vì $p \nmid 2a$, điều này cho các số nguyên $a_j$ với $a_j^2 \equiv \epsilon \pmod{p^j}$. Theo tính duy nhất trong @thm:zn-hensel, các phép nâng tương thích với nhau, nên $a_{j+1} \equiv a_j \pmod{p^j}$. Các $a_j$ lập thành một dãy Cauchy với khoảng cách $p$-adic, và giới hạn $\eta$ của nó có $\eta^2 = \epsilon$.

Với $p = 2$ và $\epsilon \equiv 1 \pmod 8$, bắt đầu với $a_3 = 1$. Nếu $a_j^2 \equiv \epsilon \pmod{2^j}$ với $j \geq 3$, thì $a_j$ hoặc $a_j + 2^{j-1}$ là một nghiệm modulo $2^{j+1}$, vì $(a_j + 2^{j-1})^2 \equiv a_j^2 + 2^j \pmod{2^{j+1}}$. Giới hạn lại là một căn bậc hai.

Về số đếm: một lớp được xác định bởi $k \bmod 2$ và bởi lớp của $\epsilon$. Modulo một số nguyên tố lẻ $p$ có hai lớp đơn vị, các bình phương và các số không phải bình phương. Modulo 8 có bốn lớp, 1, 3, 5 và 7.
:::

Với $p$ lẻ, lớp của $\epsilon$ là ký hiệu Legendre $\left(\frac{\epsilon}{p}\right)$ (@def:qres-legendre), và tiêu chuẩn Euler tính được nó. Với $p = 2$, lớp đó là $\epsilon \bmod 8$.

## Các đồng dư chặn một phủ

Để chứng tỏ rằng $C_{d_1, d_2}$ không có điểm trên $\mathbb{Q}_p$, lấy một điểm $[u : v : w : t]$ và nhân các tọa độ với một lũy thừa của $p$. Khi đó chúng nằm trong $\mathbb{Z}_p$ và không phải tất cả đều chia hết cho $p$. Ta gọi một nghiệm như vậy là nguyên thủy. Rút gọn của nó modulo $p^j$ là một nghiệm của các đồng dư với $u, v, w, t$ không cùng chia hết cho $p$. Vậy nếu các đồng dư modulo $p^j$ không có nghiệm như vậy, phủ không có điểm $p$-adic.

Đây là trường hợp giải quyết $n = 2$. Đường cong $E_2 : y^2 = x^3 - 4x$ có $e_1 = 0$, $e_2 = 2$, $e_3 = -2$, và phủ $C_{1,2}$ là
$$ u^2 - 2v^2 = 2t^2 , \qquad u^2 - 2w^2 = -2t^2 . $$
Lấy một nghiệm nguyên thủy trên $\mathbb{Z}_2$. Phương trình đầu làm cho $u^2$ chẵn, nên $u$ chẵn và $4 \mid u^2$. Nếu $t$ chẵn thì $4 \mid 2v^2$ và $4 \mid 2w^2$, nên $v$ và $w$ chẵn, và nghiệm không nguyên thủy. Vậy $t$ lẻ. Khi đó $2(t^2 + v^2) = u^2 \equiv 0 \pmod 4$ làm cho $v$ lẻ, và tương tự $w$ lẻ.

Bây giờ một bình phương lẻ đồng dư 1 modulo 8 và một bình phương chẵn đồng dư 0 hoặc 4. Cộng hai phương trình cho $2u^2 = 2v^2 + 2w^2$, nên $u^2 = v^2 + w^2 \equiv 2 \pmod 8$. Không bình phương nào đồng dư 2 modulo 8. Vậy $C_{1,2}$ không có điểm trên $\mathbb{Q}_2$, và không có điểm trên $\mathbb{Q}$. @fig:tdsc-padic-test cho thấy cùng vật cản đó dưới dạng một bảng các thặng dư.

::: figure fig:tdsc-padic-test {fig=t4-tdsc-padic-test width=0.65}
Phủ $C_{1,2}$ của $y^2 = x^3 - 4x$ modulo 8. Mỗi ô là một cặp thặng dư của $(u^2, t^2)$ modulo 8, trong các bình phương 0, 1 và 4. Một ô được tô khi $u^2 - 2t^2$ và $u^2 + 2t^2$ cùng nằm trong $\{0, 2\}$, các thặng dư của $2v^2$ và $2w^2$. Chỉ các ô $(0, 0)$ và $(0, 4)$ được tô. Ở cả hai ô, $u$ và $t$ chẵn, và khi đó $v$ và $w$ cũng chẵn.
:::

## Nguyên lý Hasse

Một họ phương trình thỏa mãn **nguyên lý Hasse** nếu mỗi thành viên giải được địa phương có một điểm hữu tỉ. Với các conic, nguyên lý này đúng. Cho $a$, $b$, $c$ là các số nguyên khác không, không có ước chính phương và đôi một nguyên tố cùng nhau. Theo kết quả của Legendre @thm:dio-legendre, $ax^2 + by^2 + cz^2 = 0$ có một điểm hữu tỉ đúng khi hai điều kiện được thỏa mãn. Thứ nhất, $a$, $b$, $c$ không cùng dấu. Thứ hai, $-bc$, $-ca$, $-ab$ là các bình phương modulo $|a|$, $|b|$, $|c|$. Các điều kiện này là điểm thực và các điểm $p$-adic, viết dưới dạng đồng dư.

Một phủ cấp 2 không phải là một conic, mà là giao của hai mặt bậc hai. Với những đường cong như vậy, nguyên lý Hasse có thể sai. Khi nó sai, các phép thử địa phương để lại một ứng viên mà phủ của nó không có điểm hữu tỉ, và phép xuống thang không quyết định được hạng. @sec:tdsc-selmer đo sự thất bại này.

## Lưới các ứng viên

Các phép thử địa phương khớp vào một vòng lặp trên các ứng viên. Thêm một sự kiện nữa giữ cho vòng lặp hữu hạn. Với một số nguyên tố $p$ ngoài $S \cup \{2\}$, mọi ứng viên đều qua phép thử tại $p$, nên chỉ cần thử các số nguyên tố của $S$ và 2 [@silverman2009, Chapter X]. Cùng tài liệu đó cho kích thước của ảnh địa phương: $\delta(E(\mathbb{Q}_p))$ có 4 phần tử khi $p$ lẻ, và 8 phần tử khi $p = 2$.

::: algorithm alg:tdsc-grid (Lưới các ứng viên)
Đầu vào: các số nguyên phân biệt $e_1$, $e_2$, $e_3$.

1. Liệt kê các ứng viên $(d_1, d_2)$ của @thm:tdsc-image-finite, và tập $S$.
2. Phép thử thực. Giữ $(d_1, d_2)$ nếu có một số thực $x$ với $f(x) \geq 0$ cho $\phi_1$ và $\phi_2$ các dấu của $d_1$ và $d_2$.
3. Với mỗi $p \in S \cup \{2\}$, tính $\delta(E(\mathbb{Q}_p))$. Thử các điểm có $x = a p^j$ với các số nguyên nhỏ $a$ và $j$, và kiểm tra $f(x)$ có là bình phương hay không theo @prop:tdsc-local-test. Đóng các ảnh dưới phép nhân cho tới khi nhóm có 4 hoặc 8 phần tử.
4. Giữ $(d_1, d_2)$ nếu các lớp của nó trong $\mathbb{Q}_p^\times/\mathbb{Q}_p^{\times 2}$ nằm trong $\delta(E(\mathbb{Q}_p))$ với mọi $p$ của bước 3.
5. Trả về các cặp được giữ.
:::

Mọi cặp bị lưới loại bỏ có một phủ không có điểm hữu tỉ. Mọi cặp được lưới giữ lại có một phủ giải được địa phương. Bước 3 cần kích thước đã trích dẫn, để biết khi nào nó đã tìm được toàn bộ ảnh địa phương.

::: check chk:tdsc-local
1. Những lớp nào trong $3$, $-1$, $6$, $17$ là bình phương trong $\mathbb{Q}_2$? Những lớp nào trong $2$, $-1$, $3$ là bình phương trong $\mathbb{Q}_3$?
2. Phủ $C_{-1,1}$ của $y^2 = x^3 - 4x$ có điểm thực không?
3. Vì sao ta có thể giả sử một điểm $p$-adic của một phủ có $u, v, w, t \in \mathbb{Z}_p$, không cùng chia hết cho $p$?
:::
