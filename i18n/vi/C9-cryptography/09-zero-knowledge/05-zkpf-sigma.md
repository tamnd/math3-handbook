---
title: "Ba lượt"
source: content/C9-cryptography/09-zero-knowledge/05-zkpf-sigma.md
source_hash: "de436dbe"
translator: agent
reviewed_by: ""
---

Giao thức của Schnorr ở Mục 8.4 có ba lượt: một cam kết, một câu thách đấu và một câu trả lời. Mục này đặt tên cho hình dạng đó, chứng minh rằng hai câu trả lời cho cùng một cam kết làm cho giao thức thành một chứng minh tri thức, và ghép hai giao thức như vậy thành một chứng minh rằng một trong hai mệnh đề là đúng.

## Giao thức Sigma

Cho $R$ là một quan hệ mà các cặp $(x, w)$ của nó kiểm tra được trong thời gian đa thức theo $\lvert x \rvert$. Ta gọi $x$ là mệnh đề và $w$ là một nhân chứng cho mệnh đề đó.

::: definition def:zkpf-sigma (Giao thức Sigma)
Một **giao thức Sigma** cho $R$ với một tập thách đấu hữu hạn $\mathcal{C}$ là một cặp thuật toán hiệu quả, gồm một bên chứng minh $\mathcal{P}$ nhận $(x, w)$ và một bên kiểm chứng $\mathcal{V}$ nhận $x$. Một lần chạy có ba lượt.

1. Bên $\mathcal{P}$ rút các lựa chọn ngẫu nhiên và gửi một thông điệp đầu $a$.
2. Bên $\mathcal{V}$ gửi một câu thách đấu $e$, rút theo phân phối đều từ $\mathcal{C}$.
3. Bên $\mathcal{P}$ gửi một câu trả lời $z$.

Sau đó $\mathcal{V}$ chấp nhận hoặc bác bỏ bằng một phép kiểm tra tất định trên $(x, a, e, z)$. Bộ ba $(a, e, z)$ là một bản ghi, và bản ghi được chấp nhận nếu phép kiểm tra qua được. Giao thức có ba tính chất.

1. Tính đầy đủ: với $(x, w) \in R$, mọi lần chạy trung thực đều được chấp nhận.
2. Tính đúng đắn đặc biệt: một thuật toán hiệu quả $\mathcal{E}$ nhận $x$ và hai bản ghi được chấp nhận $(a, e, z)$ và $(a, e', z')$ với $e \ne e'$, và xuất ra $w$ với $(x, w) \in R$.
3. Tính không tiết lộ tri thức đặc biệt cho bên kiểm chứng trung thực: một thuật toán hiệu quả $\mathcal{S}$ nhận $x$ và $e \in \mathcal{C}$, và xuất ra $(a, z)$. Với mỗi $(x, w) \in R$ và mỗi $e \in \mathcal{C}$, bộ ba $(a, e, z)$ có phân phối của một lần chạy trung thực với câu thách đấu $e$. Với mọi $x$ khác và mỗi $e$, bộ ba này vẫn được chấp nhận.
:::

Tên gọi đến từ ba mũi tên của một lần chạy, đi zíc zắc như chữ $\Sigma$. Giao thức của Schnorr (@def:dsig-identification) là mẫu hình. Mệnh đề là $x = y$ trong một nhóm có cấp nguyên tố $q$ với phần tử sinh $g$, và một nhân chứng là $w$ với $y = g^w$. Bên chứng minh gửi $a = g^k$ với một $k$ có phân phối đều, và trả lời $z = k + e w \bmod q$. Phép kiểm tra là $g^z = a \, y^e$, như trong @eq:dsig-schnorr-check. Tính đúng đắn đặc biệt là @eq:dsig-extract: từ $g^z y^{-e} = g^{z'} y^{-e'}$ ta có $w = (z - z')(e - e')^{-1} \bmod q$. Với bộ mô phỏng, hãy rút một $z$ có phân phối đều và đặt $a = g^z y^{-e}$, như trong @eq:dsig-simulate. Mục 8.4 chứng minh rằng khi đó $(a, e, z)$ có phân phối của một lần chạy trung thực.

::: example ex:zkpf-schnorr-simulated (Một bản ghi mô phỏng)
Lấy nhóm mẫu, với $P = 2039$, $q = 1019$, $g = 4$, và khóa $y = 4^{123} \bmod 2039 = 572$ của @ex:dsig-two-runs. Bộ mô phỏng nhận $e = 5$, rút $z = 500$ và tính $a = 4^{500} \cdot 572^{-5} \bmod 2039 = 1626$. Phép kiểm tra đúng: $4^{500} \bmod 2039 = 277$, và $1626 \cdot 572^5 \bmod 2039 = 277$.

Một bên chứng minh trung thực gửi cùng bản ghi này khi số dùng một lần của nó là $k = \log_4 1626 = 904$, vì $904 + 5 \cdot 123 = 1519 \equiv 500 \pmod{1019}$. Theo cách này, mỗi $z$ ứng với đúng một số dùng một lần. Vậy bộ mô phỏng và bên chứng minh trung thực cho mỗi bản ghi $(a, 5, z)$ cùng xác suất $1/1019$.
:::

Tính chất thứ ba chỉ nói về bên kiểm chứng trung thực, là bên rút $e$ độc lập với $a$. Một bên kiểm chứng tính $e$ từ $a$ thì khó mô phỏng hơn. Phương pháp của Mục 9.2 đoán câu thách đấu, và một phép đoán chỉ đúng với xác suất $1/\lvert\mathcal{C}\rvert$. Với $\mathcal{C} = \{0, 1\}$, phép đoán đúng một nửa số lần, và chứng minh cho đẳng cấu đồ thị của Mục 9.2 là một giao thức Sigma loại này. Mục 9.6 tận dụng điểm yếu này: khi $e$ là một giá trị băm của $a$, không cần đến bên kiểm chứng nữa.

## Chứng minh tri thức

Tính đúng đắn nói rằng một mệnh đề sai hiếm khi được chấp nhận. Với giao thức của Schnorr, điều này không nói lên gì, vì mọi $y$ trong nhóm đều có một lôgarit. Khẳng định của bên chứng minh mạnh hơn: nó biết một nhân chứng. Ta làm cho khẳng định này chính xác bằng một thuật toán lấy được nhân chứng ra từ mọi bên chứng minh thuyết phục được bên kiểm chứng.

Cho $\mathcal{P}^*$ là một bên chứng minh bất kỳ, không có giới hạn nào cho thời gian của nó. Cố định các lựa chọn ngẫu nhiên $\rho$ của nó. Khi đó thông điệp đầu $a$ của nó là một hàm của $\rho$, và câu trả lời $z$ của nó là một hàm của $\rho$ và $e$. Một thuật toán có quyền truy cập tua lại tới $\mathcal{P}^*$ nếu nó có thể chọn $\rho$, hỏi $a$, và hỏi câu trả lời cho mỗi câu thách đấu mà nó chọn, với cùng $\rho$. Mỗi lần gọi như vậy được tính là một bước.

::: definition def:zkpf-knowledge (Chứng minh tri thức)
Cho $(\mathcal{P}, \mathcal{V})$ là một giao thức cho $R$, và cho $\kappa \in [0, 1)$. Giao thức này là một **chứng minh tri thức** với sai số tri thức $\kappa$ nếu có một thuật toán $\mathcal{K}$ có tính chất sau. Với mọi bên chứng minh $\mathcal{P}^*$ và mọi $x$, gọi $\varepsilon$ là xác suất để $\mathcal{P}^*$ làm cho $\mathcal{V}$ chấp nhận trên $x$. Nếu $\varepsilon > \kappa$, thì $\mathcal{K}$, khi có quyền truy cập tua lại tới $\mathcal{P}^*$, xuất ra một $w$ thỏa mãn $(x, w) \in R$ với xác suất ít nhất là $(\varepsilon - \kappa)^2$, trong thời gian đa thức theo $\lvert x \rvert$. Thuật toán $\mathcal{K}$ là một **bộ trích xuất tri thức**.
:::

Nếu $x$ không có nhân chứng nào thì bộ trích xuất không thể thành công. Vậy không bên chứng minh nào qua được với xác suất lớn hơn $\kappa$, và một chứng minh tri thức có sai số đúng đắn không vượt quá $\kappa$. Một bộ trích xuất thành công với xác suất $\delta$ có thể được chạy lại với các lựa chọn ngẫu nhiên mới. Sau khoảng $1/\delta$ lần chạy, nó thành công với xác suất lớn hơn $1/2$.

::: theorem thm:zkpf-knowledge (Tính đúng đắn đặc biệt dẫn tới chứng minh tri thức)
Một giao thức Sigma cho $R$ với một tập thách đấu gồm $N$ phần tử là một chứng minh tri thức với sai số tri thức $1/N$.
:::

::: proof
Bộ trích xuất $\mathcal{K}$ rút các lựa chọn ngẫu nhiên $\rho$ cho $\mathcal{P}^*$ và hai câu thách đấu $e, e'$, theo phân phối đều và độc lập từ $\mathcal{C}$. Bộ trích xuất hỏi $a$, hỏi câu trả lời $z$ cho $e$ và hỏi câu trả lời $z'$ cho $e'$. Nếu cả hai bản ghi $(a, e, z)$ và $(a, e', z')$ đều được chấp nhận và $e \ne e'$, thì nó xuất ra $\mathcal{E}(x, (a, e, z), (a, e', z'))$. Trái lại, nó xuất ra “thất bại”. Bộ trích xuất gọi $\mathcal{P}^*$ ba lần, nên nó chạy trong thời gian đa thức. Khi bộ trích xuất không thất bại, đầu ra của nó là một nhân chứng, theo tính đúng đắn đặc biệt.

Với các lựa chọn ngẫu nhiên $\rho$ cố định, gọi $p(\rho)$ là tỉ lệ các câu thách đấu $e \in \mathcal{C}$ mà bản ghi tương ứng của $\mathcal{P}^*$ được chấp nhận. Khi đó $\varepsilon = \mathbf{E}[p(\rho)]$. Với $\rho$ cho trước, các câu thách đấu $e$ và $e'$ độc lập, nên cả hai bản ghi được chấp nhận với xác suất $p(\rho)^2$. Với $\rho$ cho trước, biến cố “$e = e'$ và bản ghi được chấp nhận” có xác suất $p(\rho)/N$. Vậy
$$ \Pr[\mathcal{K} \text{ thành công}] = \mathbf{E}\Bigl[p(\rho)^2 - \frac{p(\rho)}{N}\Bigr] \ge \varepsilon^2 - \frac{\varepsilon}{N} , $$ {#eq:zkpf-rewind}
trong đó bước bất đẳng thức dùng $\mathbf{E}[p(\rho)^2] \ge \mathbf{E}[p(\rho)]^2$, là bất đẳng thức Jensen (@thm:jensen) cho hàm lồi $t \mapsto t^2$. Với $\varepsilon \ge 1/N$,
$$ \varepsilon^2 - \frac{\varepsilon}{N} - \Bigl(\varepsilon - \frac{1}{N}\Bigr)^2 = \frac{1}{N}\Bigl(\varepsilon - \frac{1}{N}\Bigr) \ge 0 . $$
Vậy $\mathcal{K}$ thành công với xác suất ít nhất là $(\varepsilon - 1/N)^2$.
:::

Cận $\varepsilon(\varepsilon - 1/N)$ của @eq:zkpf-rewind là bổ đề rẽ nhánh (@lem:dsig-forking) với một truy vấn băm. Giống như bộ mô phỏng của Mục 9.2, bộ trích xuất có được sức mạnh của mình từ việc tua lại. @fig:zkpf-extractor cho thấy hai lần chạy và bước lấy trung bình.

::: figure fig:zkpf-extractor {fig=c9-zkpf-extractor width=0.95}
(a) Bộ trích xuất cho giao thức của Schnorr với các con số của @ex:dsig-two-runs. Một thông điệp đầu $a = 360$ nhận hai câu thách đấu, các câu trả lời $692$ và $165$ qua được, và $w = (692 - 165)/(5 - 9) \bmod 1019 = 123$. (b) Một bảng cho một bên chứng minh gian lận với 16 giá trị của các lựa chọn ngẫu nhiên của nó (các hàng) và $N = 8$ câu thách đấu (các cột). Một ô tô đặc là một bản ghi được chấp nhận, và 75 trong 128 ô được tô đặc, nên $\varepsilon = 75/128 \approx 0.59$. Bộ trích xuất chọn một hàng và hai cột. Bộ trích xuất thành công khi hai cột khác nhau và cả hai ô đều được tô đặc, với xác suất $99/256 \approx 0.39$. Cận @eq:zkpf-rewind cho $\varepsilon(\varepsilon - 1/8) = 4425/16384 \approx 0.27$.
:::

## Các lôgarit bằng nhau và một trong hai mệnh đề

Có các giao thức Sigma cho nhiều quan hệ của nhóm. Giao thức của Chaum và Pedersen [@chaumpedersen1993] chứng minh rằng hai lôgarit bằng nhau. Mệnh đề là $(h, A, B)$ với $h \in \mathbb{G}$, và một nhân chứng là $w$ với $A = g^w$ và $B = h^w$.

1. Bên chứng minh rút một $k \in \mathbb{Z}/q\mathbb{Z}$ có phân phối đều và gửi $a = (a_1, a_2) = (g^k, h^k)$.
2. Bên kiểm chứng gửi một $e \in \mathbb{Z}/q\mathbb{Z}$ có phân phối đều.
3. Bên chứng minh gửi $z = k + e w \bmod q$.

Bên kiểm chứng chấp nhận nếu
$$ g^z = a_1 A^e \quad \text{và} \quad h^z = a_2 B^e . $$ {#eq:zkpf-dleq}
Đây là giao thức của Schnorr được chạy hai lần với cùng một số dùng một lần và cùng một câu thách đấu. @exr:zkpf-dleq chứng minh ba tính chất. Chẳng hạn, chiếc hộp $(C_1, C_2) = (g^r, g^m h^r)$ của @eq:zkpf-elgamal-commitment chứa $m = 0$ khi và chỉ khi $(h, C_1, C_2)$ là một mệnh đề đúng với nhân chứng $r$. Vậy bên chứng minh cho thấy rằng $m = 0$ mà không đưa ra $r$.

Bây giờ cho $R_0$ và $R_1$ là các quan hệ có giao thức Sigma với cùng tập thách đấu $\mathbb{Z}/q\mathbb{Z}$. Mệnh đề $(x_0, x_1)$ đúng nếu $x_0$ có một nhân chứng cho $R_0$ hoặc $x_1$ có một nhân chứng cho $R_1$. Bên chứng minh biết một nhân chứng $w$ cho một phía $b$. Bên chứng minh chạy phía đó một cách trung thực và mô phỏng phía kia, với một câu thách đấu mà nó chọn trước.

::: algorithm alg:zkpf-or (Một chứng minh rằng một trong hai mệnh đề là đúng)
1. đầu vào: các mệnh đề $x_0, x_1$; với bên chứng minh, một phía $b \in \{0, 1\}$ và một nhân chứng $w$ cho $x_b$
2. bên $\mathcal{P}$: rút một $e_{1-b} \in \mathbb{Z}/q\mathbb{Z}$ có phân phối đều và chạy bộ mô phỏng của phía $1 - b$ trên giá trị này để có $(a_{1-b}, z_{1-b})$
3. bên $\mathcal{P}$: chạy lượt đầu của phía $b$ với $w$ để có $a_b$, và gửi $(a_0, a_1)$
4. bên $\mathcal{V}$: gửi một $e \in \mathbb{Z}/q\mathbb{Z}$ có phân phối đều
5. bên $\mathcal{P}$: đặt $e_b := e - e_{1-b}$, trả lời $e_b$ ở phía $b$ để có $z_b$, và gửi $(e_0, z_0, e_1, z_1)$
6. bên $\mathcal{V}$: chấp nhận nếu $e_0 + e_1 = e$ và $(a_i, e_i, z_i)$ được chấp nhận ở phía $i$, với $i = 0$ và $i = 1$
:::

::: proposition prop:zkpf-or (Chứng minh rằng một trong hai mệnh đề là đúng)
@alg:zkpf-or là một giao thức Sigma cho quan hệ của các cặp $(x_0, x_1)$ có một nhân chứng cho $x_0$ hoặc cho $x_1$. Khi cả hai phía đều có nhân chứng, các bản ghi của giao thức có cùng phân phối với $b = 0$ và với $b = 1$.
:::

Chứng minh là @exr:zkpf-or. Cách dựng này là của Cramer, Damgård và Schoenmakers [@cramer1994]. Phép kiểm tra $e_0 + e_1 = e$ là cốt lõi của cách dựng. Bên chứng minh có thể chọn một trong hai câu thách đấu, nhưng không chọn được cả hai, nên nó phải trả lời một phía một cách trung thực. Khẳng định thứ hai nói rằng bên kiểm chứng không biết được bên chứng minh biết phía nào. @fig:zkpf-or cho thấy phép tách cho lá phiếu của Mục 9.6, trong đó mỗi phía là một chứng minh các lôgarit bằng nhau.

::: figure fig:zkpf-or {fig=c9-zkpf-or width=0.95}
Câu thách đấu được tách trong lá phiếu của Mục 9.6. Lá phiếu là $(C_1, C_2) = (522, 701) = (4^{300}, 4 \cdot 1777^{300})$ dưới khóa $h = 1777$. Phía 0 khẳng định $\log_g C_1 = \log_h C_2$, và khẳng định này sai. Phía 1 khẳng định $\log_g C_1 = \log_h (C_2/g)$, và khẳng định này đúng. Bên chứng minh đã chọn $e_0 = 128$ và $z_0 = 344$ và tính $a_0$. Khi đó câu thách đấu $e = 840$ cố định $e_1 = 712$, và phía đúng trả lời $z_1 = 51$. Chương trình kiểm tra cả hai phía bằng @eq:zkpf-dleq.
:::

::: check chk:zkpf-sigma
1. Trong giao thức của Schnorr với $y = 572$ trong nhóm mẫu, bộ mô phỏng nhận $e = 2$ và rút $z = 10$. Hãy tính $a$, và tìm số dùng một lần khiến một bên chứng minh trung thực gửi cùng bản ghi này.
2. Một bên chứng minh gian lận qua được giao thức của Schnorr có $N = 8$ câu thách đấu với xác suất $1/2$. Hãy tìm một cận dưới cho xác suất để bộ trích xuất của @thm:zkpf-knowledge thành công.
3. Trong @alg:zkpf-or, giả sử bên kiểm chứng không kiểm tra $e_0 + e_1 = e$. Một bên chứng minh không có nhân chứng nào qua được bằng cách nào?
:::
