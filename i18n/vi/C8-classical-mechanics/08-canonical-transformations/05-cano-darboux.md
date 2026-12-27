---
title: "Định lý Darboux"
source: content/C8-classical-mechanics/08-canonical-transformations/05-cano-darboux.md
source_hash: "4b91cf3c"
translator: agent
reviewed_by: ""
---

Trong một phân thớ đối tiếp xúc, các tọa độ tự nhiên là chính tắc. Một đa tạp symplectic như mặt cầu với dạng diện tích của nó thì được cho mà không có các tọa độ như vậy. Chúng có tồn tại không?

## Tại một điểm

Tại một điểm duy nhất, câu hỏi thuộc về đại số tuyến tính. Theo @thm:form-symplectic-basis, không gian $T_zN$ với dạng không suy biến $\omega_z$ có một [[symplectic-basis|cơ sở symplectic]] $e_1, \dots, e_n, f_1, \dots, f_n$, với
$$ \omega_z(e_i, e_j) = 0 , \qquad \omega_z(f_i, f_j) = 0 , \qquad \omega_z(e_i, f_j) = \delta_{ij} . $$
@alg:form-symplectic-basis tính một cơ sở như vậy. Cho một vectơ có các tọa độ $(q, p)$, tức là $w = \sum(q^ie_i + p_if_i)$. Trong chúng $\omega_z = \sum dq^i \wedge dp_i$. Nói riêng, một dạng có hệ số hằng trên $\mathbb{R}^{2n}$ có các tọa độ chính tắc tuyến tính. Với một dạng có hệ số biến thiên, một bản đồ thích hợp tại $z$ nói chung không thích hợp tại các điểm khác gần $z$.

## Trong mặt phẳng

::: proposition prop:cano-darboux-planar (Tọa độ chính tắc cho một dạng diện tích)
Cho $f$ là một hàm trơn không có không điểm trên một tập mở $U \subseteq \mathbb{R}^2$, và cho $\sigma = f\,dx \wedge dy$. Cho hình chữ nhật mở $R = (x_0 - a, x_0 + a) \times (y_0 - b, y_0 + b)$ nằm trong $U$. Khi đó
$$ X = x , \qquad Y(x, y) = \int_{y_0}^yf(x, s)\,ds $$ {#eq:cano-darboux-planar}
là các tọa độ chính tắc trên $R$: ánh xạ $(X, Y)$ là một vi phôi từ $R$ lên một tập mở, và $dX \wedge dY = \sigma$.
:::

::: lean prop:cano-darboux-planar
:::

Bạn chứng minh điều này trong @exr:cano-darboux-planar. Tích phân ở lại trong $R$, và đó là lý do ta lấy một hình chữ nhật. Trong một $U$ tổng quát, đoạn thẳng đứng từ $(x, y_0)$ đến $(x, y)$ có thể ra khỏi $U$.

::: example ex:cano-darboux-planar (Các dải diện tích thẳng)
Cho $f = 1 + x^2 + y^2$ trên mặt phẳng và $y_0 = 0$. Khi đó $Y = (1 + x^2)y + \frac13y^3$. Trong @fig:cano-darboux-planar, các đường cong $Y = \text{const}$ được vẽ trong mặt phẳng của $x$ và $y$. Cùng với các đường thẳng $x = \text{const}$, chúng cắt mặt phẳng thành các ô có cùng $\sigma$-diện tích $\frac14$. Trong mặt phẳng của $X$ và $Y$, các ô này là những hình vuông bằng nhau.
:::

::: figure fig:cano-darboux-planar {fig=c8-cano-darboux-planar width=0.95}
Tọa độ chính tắc cho $\sigma = (1 + x^2 + y^2)\,dx \wedge dy$. (a) Các đường thẳng $x = \text{const}$ và các đường cong $Y = \text{const}$, các giá trị cách nhau $\frac12$. (b) Cùng lưới đó trong các tọa độ $X$ và $Y$. Ô tô bóng có $\sigma$-diện tích $\frac14$ trong (a) và diện tích thông thường $\frac14$ trong (b).
:::

::: example ex:cano-sphere (Độ cao trên mặt cầu)
Trên mặt cầu đơn vị, dùng kinh độ $\varphi$ và vĩ độ $\beta$, với $\lvert\beta\rvert < \pi/2$. Dạng diện tích ứng với pháp tuyến hướng ra ngoài là $\cos\beta\,d\varphi \wedge d\beta$. Với $y_0 = 0$ ta được $Y = \sin\beta$, tức là độ cao $z$. Vậy $\sigma = d\varphi \wedge dz$, và kinh độ cùng với độ cao là các tọa độ chính tắc ở ngoài hai cực và một kinh tuyến. Chúng giữ nguyên các diện tích: đới cầu giữa hai độ cao có diện tích bằng $2\pi$ lần hiệu của hai độ cao.
:::

## Định lý tổng quát

::: theorem thm:cano-darboux (Định lý Darboux) {lean="none: Mathlib không có định lý Darboux, và ở đây sách chỉ cho ý tưởng của chứng minh"}
Cho $\omega$ là một $2$-dạng đóng không suy biến trên một đa tạp $N$ có số chiều $2n$. Khi đó mỗi điểm của $N$ có một lân cận với các tọa độ chính tắc, tức là một bản đồ với $\omega = \sum_i dq^i \wedge dp_i$.
:::

Ta phát biểu định lý này, như G4 làm trong @sec:dfm-symplectic, và dành chứng minh đầy đủ cho G16 (@thm:darb-darboux). Các chứng minh có trong [@arnold1989, §43] và [@lee2013, Chapter 22]. Ý tưởng của Moser rất ngắn. Chọn một bản đồ mà trong đó điểm này là $0$ và $\omega$ tại $0$ có dạng chuẩn $\omega_0 = \sum dq^i \wedge dp_i$, được mở rộng với các hệ số hằng. Nối hai dạng bằng $\omega_t = \omega_0 + t(\omega - \omega_0)$. Gần $0$, mọi $\omega_t$ với $0 \le t \le 1$ đều không suy biến. Theo bổ đề Poincaré (@thm:drc-poincare-lemma) $\omega - \omega_0 = d\alpha$, và ta có thể chọn $\alpha = 0$ tại điểm $0$. Cho các trường $Z_t$ được xác định bởi $i_{Z_t}\omega_t = -\alpha$. Dòng của các trường này mang $\omega_0$ tới $\omega$ gần $0$, vì sự thay đổi của $\omega_t$ theo $t$ và sự thay đổi dọc theo $Z_t$ triệt tiêu nhau. Bạn điền các bước còn thiếu trong @exr:cano-moser.

Cả hai giả thiết về $\omega$ đều cần thiết. Nếu $\omega = \sum dq^i \wedge dp_i$ gần mỗi điểm, thì $\omega$ đóng và không suy biến.

Định lý này có một mặt đáng ngạc nhiên. Một [[riemannian-metric|mêtric Riemann]] có độ cong, và nói chung không bản đồ nào làm nó bằng mêtric phẳng gần một điểm. Một dạng symplectic không có bất biến địa phương nào như vậy. Gần một điểm, mọi đa tạp symplectic có cùng số chiều trông như nhau. Sự khác nhau giữa chúng chỉ có thể xuất hiện ở quy mô toàn cục, chẳng hạn trong tổng thể tích.

::: check chk:cano-darboux
1. Tìm các tọa độ chính tắc $(X, Y)$ với $X = r$ cho $r\,dr \wedge d\theta$ trên $r > 0$, $\lvert\theta\rvert < \pi$. Tìm các tọa độ khác mà trong đó $Y = \theta$.
2. Cho $\sigma = (1 + y^2)\,dx \wedge dy$. Tìm $(X, Y)$ theo @prop:cano-darboux-planar với $y_0 = 0$.
3. Trên $\mathbb{R}^4$ cho $\sigma = (1 + (q^2)^2)\,dq^1 \wedge dp_1 + dq^2 \wedge dp_2$. Vì sao @thm:cano-darboux không áp dụng được?
:::
