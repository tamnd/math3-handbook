---
title: "Các lũy thừa của p trên đường thẳng"
source: content/G14-cohomology-of-schemes/11-characteristic-p/01-dgen-opening.md
source_hash: "5a8388fe"
translator: agent
reviewed_by: ""
---

## Các dạng không có nguyên hàm

Từ đây trở đi, $p$ là một số nguyên tố và là đặc số của một trường. Trong Chương 10, chữ $p$ là bậc của một dạng và $\ell$ là đặc số. Trong chương này, các dạng có bậc $i$ và các đối xích Čech có bậc $j$. Vậy trang thứ nhất của dãy phổ từ Hodge đến de Rham là $E_1^{i,j} = H^j(X, \Omega^i_X)$.

Cho $k$ là một trường có đặc số $p$. Trên đường thẳng $\mathbb{A}^1_k$, mỗi dạng $h\,dz$ với $h \in k[z]$ đều đóng, và $d(z^m) = mz^{m-1}\,dz$. Nhân tử $m$ bằng $0$ với $m = p, 2p, 3p, \dots$. Điều này có hai hệ quả. Các hàm $z^p, z^{2p}, \dots$ có vi phân bằng $0$, như thể chúng là các hằng số. Và các dạng
$$ z^{p-1}\,dz, \quad z^{2p-1}\,dz, \quad z^{3p-1}\,dz, \quad \dots $$ {#eq:dgen-strips}
không có nguyên hàm. Với $p = 3$, không có đa thức nào có vi phân là $z^2\,dz$, $z^5\,dz$ hoặc $z^8\,dz$.

Vậy $H^0_{\mathrm{dR}}(\mathbb{A}^1/k)$ và $H^1_{\mathrm{dR}}(\mathbb{A}^1/k)$ có số chiều vô hạn trên $k$. Không có gì trong tôpô của một đường thẳng giống như vậy.

## Một đường thẳng thứ hai

Các nhóm này lớn, nhưng chúng có một quy luật (@fig:dgen-cartier). Đặt $t = z^p$. Vi phân là tuyến tính trên $k[t]$, vì $d(z^p g) = z^p\,dg$. Hạt nhân của $d$ trên $k[z]$ là vành $k[t]$. Các dạng trong @eq:dgen-strips là $t^m \cdot z^{p-1}\,dz$ với $m \geq 0$. Vậy
$$ H^0_{\mathrm{dR}}(\mathbb{A}^1/k) = k[t] , \qquad H^1_{\mathrm{dR}}(\mathbb{A}^1/k) = k[t] \cdot [z^{p-1}\,dz] . $$ {#eq:dgen-line}
Các hàm và các dạng trên một đường thẳng có tọa độ $t$ trông cũng giống như vậy: chúng là $k[t]$ và $k[t]\,dt$. Lớp của $z^{p-1}\,dz$ giữ vai trò của $dt$.

::: figure fig:dgen-cartier {fig=g14-dgen-cartier width=0.95}
Phức $k[z] \to k[z]\,dz$ trong đặc số $3$. Một chấm ở hàng trên là một hàm $z^m$, và một chấm ở hàng dưới là một dạng $z^m\,dz$. Một mũi tên nối $z^m$ với $z^{m-1}\,dz$ nếu $m$ không chia hết cho $3$. Số ở một mũi tên là $m$ modulo $3$, tức là nhân tử trong $d(z^m) = mz^{m-1}\,dz$. Các chấm đặc không có mũi tên. Chúng là các lũy thừa của $t = z^3$ ở trên, và các dạng $t^m z^2\,dz$ ở dưới.
:::

Vì sao lại là dạng này? Trên các số nguyên, ta có $d(z^p) = p\,z^{p-1}\,dz$. Vậy $z^{p-1}\,dz$ là vi phân của $t = z^p$ sau một phép chia cho $p$. Trong đặc số $p$, ta không thể chia cho $p$. Nhưng một bội của $p$ modulo $p^2$ có một thương modulo $p$.

## Ba câu hỏi

1. *Các lược đồ trơn.* Với mỗi $X$ trơn trên $k$, các bó đối đồng điều của $\Omega^\bullet_X$ có phải là các bó dạng trên một lược đồ thứ hai không? @sec:dgen-cartier trả lời câu hỏi này.
2. *Các lược đồ riêng.* Giả sử thêm rằng $X$ là riêng. Nếu phức $\Omega^\bullet_X$ là tổng trực tiếp của các bó đối đồng điều của nó thì ta có thể đọc ngay $\dim_k H^m_{\mathrm{dR}}(X/k)$ dưới dạng một tổng các số Hodge. Khi nào điều này xảy ra? Với $k$ hoàn chỉnh, Deligne và Illusie đã tìm ra một điều kiện: $X$ có một phiên bản modulo $p^2$, và số chiều của nó nhỏ hơn $p$ [@deligneillusie1987, Định lý 2.1]. Ta chứng minh định lý của họ trong @sec:dgen-deligne-illusie.
3. *Đặc số $0$.* Một lược đồ xạ ảnh trơn trên $\mathbb{Q}$ có các phương trình với hệ số nguyên. Ta có thể rút gọn chúng modulo $p$ và modulo $p^2$ với mọi $p$ lớn. Khi đó đặc số $p$ có nói lên điều gì trên $\mathbb{Q}$ không? Trong @sec:dgen-degeneration, điều này cho ta sự suy biến của dãy phổ, và định lý triệt tiêu của Kodaira, Akizuki và Nakano.

::: check chk:dgen-opening

1. Cho $p = 3$. Trong các dạng $z^4\,dz$, $(z^5 + z)\,dz$ và $(z + 1)^2\,dz$, những dạng nào có nguyên hàm trong $k[z]$?
2. Tìm một cơ sở của $k[z]$ trên $k[z^p]$, và ma trận của $d$ ứng với cơ sở này.
3. Vành $k[z, z^{-1}]$ thuộc về $\mathbb{G}_m$. Bây giờ hạt nhân và đối hạt nhân của $d$ là gì?
:::
