---
title: Đáp án bài kiểm tra cột mốc
source: content/G2-classical-geometry/99-back/03-g2-milestone-answers.md
source_hash: "051c6854"
translator: agent
reviewed_by: ""
---

Đây là đáp án của @sec:g2-milestone-check. Sau mỗi đáp án, phần trong ngoặc nêu tên các mục cần đọc lại. Một chứng minh đúng khác cũng đúng.

## Mặt phẳng và không gian Euclid

1. Mặt phẳng có $3^2 = 9$ điểm và $3^2 + 3 = 12$ đường thẳng. Mỗi đường thẳng có $3$ điểm, và $4$ đường thẳng đi qua mỗi điểm. Đường thẳng qua $(0, 0)$ và $(1, 2)$ là $y = 2x$, với các điểm $(0, 0)$, $(1, 2)$ và $(2, 1)$, vì $2 \cdot 2 = 4 = 1$ trong $\mathbb{F}_3$. Các đường thẳng song song với nó là $y = 2x + 1$, với các điểm $(0, 1)$, $(1, 0)$, $(2, 2)$, và $y = 2x + 2$, với các điểm $(0, 2)$, $(1, 1)$, $(2, 0)$. (@sec:hax-finite-models.)
2. Với $\rho_{0, 90^\circ}(z) = iz$ và $\rho_{1, 90^\circ}(w) = 1 + i(w - 1)$, tích là $z \mapsto 1 + i(iz - 1) = -z + 1 - i$, phép quay nửa vòng quanh điểm cố định của nó $(1 - i)/2$, tức là điểm $(1/2, -1/2)$. (@sec:ipl-classification và @sec:ipl-composition.)
3. Có $1 + 6 + 3 + 8 + 6 = 24$ phép quay. Đó là phép đồng nhất, các phép quay $\pm 90^\circ$ và $180^\circ$ quanh $3$ trục qua tâm các mặt, các phép quay $\pm 120^\circ$ quanh $4$ trục qua các đỉnh, và các phép quay $180^\circ$ quanh $6$ trục qua các cạnh. Nhóm này hoán vị bốn đường chéo chính, chỉ phép đồng nhất giữ cố định cả bốn, và $24 = |S_4|$. (@sec:isp-solid-groups.)
4. Trong một cơ sở của $\Lambda$, phép quay một góc $\theta$ có ma trận nguyên, nên vết $2 \cos \theta$ của nó là một trong các số $-2, -1, 0, 1, 2$. Vậy $\theta$ là $\pi$, $2\pi/3$, $\pi/2$, $\pi/3$ hoặc $0$. Các phép tịnh tiến của một nhóm hình nền tạo thành một lưới, và phần tuyến tính của mỗi phần tử biến lưới đó thành chính nó, nên không có phép quay nào có cấp $5$. (@sec:wpg-lattices và @sec:wpg-wallpaper.)

## Hình học afin và đường cônic

5. Có. Tích là $2 \cdot (1/2) \cdot 1 = 1$, nên theo định lý Ceva ba đường thẳng gặp nhau tại một điểm. Trong tọa độ trọng tâm, $P = (0 : 1 : 2)$, $Q = (1 : 0 : 2)$ và $R = (1 : 1 : 0)$. Các đường thẳng $AP$, $BQ$ và $CR$ chứa các điểm $(x : 1 : 2)$, $(1 : y : 2)$ và $(1 : 1 : z)$, nên chúng gặp nhau tại $(1 : 1 : 2) = (A + B + 2C)/4$. (@sec:afg-ceva-menelaus.)
6. Ma trận của dạng có các hàng $(1, 2)$ và $(2, 1)$, với trị riêng $3$ trên $(1, 1)$ và trị riêng $-1$ trên $(1, -1)$. Trong các tọa độ đã quay $u = (x + y)/\sqrt{2}$ và $v = (x - y)/\sqrt{2}$, phương trình là $3u^2 - v^2 = 1$, một đường hypebol với các trục $y = x$ và $y = -x$. Đây là dạng chuẩn Euclid, với $a = 1/\sqrt{3}$ và $b = 1$, vì đường hypebol không cần $a \ge b$. Phép co giãn $u' = \sqrt{3}\, u$ cho dạng chuẩn afin $u'^2 - v^2 = 1$. (@sec:cnq-euclidean và @sec:cnq-affine.)

## Mặt cầu và mặt phẳng xạ ảnh

7. Năm mặt gặp nhau tại mỗi đỉnh, và phép quay một góc $2\pi/5$ quanh trục qua đỉnh đó hoán vị vòng quanh chúng. Vậy mỗi góc của tam giác cầu là $2\pi/5$. Theo định lý Girard, diện tích của nó là $3 \cdot 2\pi/5 - \pi = \pi/5$. Khi đó $20 \cdot \pi/5 = 4\pi$, diện tích của $S^2$. (@sec:sph-area.)
8. Với $q = 3$ có $q^2 + q + 1 = 13$ điểm và $13$ đường thẳng, với $q + 1 = 4$ điểm trên mỗi đường thẳng. Đường thẳng là $(1, 0, 1) \times (0, 1, 1) = (-1, -1, 1) = (2, 2, 1)$, nên nó là $2x + 2y + z = 0$, với các điểm $[1 : 0 : 1]$, $[0 : 1 : 1]$, $[1 : 1 : 2]$ và $[1 : 2 : 0]$. (@sec:rpp-homogeneous và @sec:rpp-axioms.)
9. Với $(A, B; C, D) = (c - a)(d - b)/((c - b)(d - a))$ ta có $(0, 1; 2, 3) = (2 \cdot 2)/(1 \cdot 3) = 4/3$. Với liên hợp điều hòa, $(0, 1; 2, D) = 2(D - 1)/D = -1$ cho $2D - 2 = -D$, nên $D = 2/3$. (@sec:pmap-cross-ratio.)

## Mặt phẳng hyperbolic và chương trình của Klein

10. Vì $\cosh \ln 2 = 5/4$, định lý Pythagore hyperbolic cho $\cosh c = 25/16$, nên $c = \operatorname{arcosh}(25/16) \approx 1.016$. Cạnh huyền Euclid là $\sqrt{2} \ln 2 \approx 0.980$, nên cạnh huyền hyperbolic dài hơn. (@sec:hyb-trigonometry.)
11. Trong $\mathbb{D}$, $d(0, r) = 2 \operatorname{artanh} r = \ln \frac{1 + r}{1 - r}$, nên $d(0, 1/2) = \ln 3$. Ánh xạ Cayley $\psi(z) = i(1 + z)/(1 - z)$ biến $0$ thành $i$ và $1/2$ thành $3i$, và $d(i, 3i) = \ln 3$ trong $\mathbb{U}$. Diện tích của tam giác là độ hụt của nó, $\pi - \pi/2 - \pi/4 - \pi/6 = \pi/12$. (@sec:pdh-disc, @sec:pdh-half-plane và @sec:pdh-metric.)
12. Dãy là $\mathrm{E}(2) \subset \mathrm{Sim}(2) \subset \mathrm{AGL}_2(\mathbb{R}) \subset \mathrm{PGL}_3(\mathbb{R})$. Các ánh xạ afin là các ánh xạ xạ ảnh giữ nguyên đường thẳng ở vô cực, với các ma trận có hàng cuối $(0, 0, 1)$. Các phép đồng dạng làm mất khoảng cách, như $x \mapsto 2x$ cho thấy, nhưng giữ nguyên góc và tỉ số của hai khoảng cách. Các ánh xạ afin còn làm mất góc, như phép trượt $(x, y) \mapsto (x + y, y)$ cho thấy, nhưng giữ nguyên tính song song và tỉ số trên một đường thẳng. Các ánh xạ xạ ảnh làm mất cả những tính chất này, vì chúng có thể dời đường thẳng ở vô cực. Cả bốn nhóm đều giữ nguyên quan hệ liên thuộc và tỉ số kép của bốn điểm trên một đường thẳng. (@sec:erl-program và @sec:erl-hierarchy.)

## Cột mốc

13. Các phương trình $x = y + 1$ và $y = x + 1$ không có nghiệm, nên $f$ không giữ cố định điểm nào. Viết $f = \tau_{(1, 1)} \sigma_\ell$, trong đó $\ell$ là đường thẳng $y = x$ và $\sigma_\ell(x, y) = (y, x)$. Vectơ $(1, 1)$ song song với $\ell$, nên $f$ là một phép đối xứng trượt với trục $\ell$. Với các đường thẳng $m_1 \colon x + y = 0$ và $m_2 \colon x + y = 1$ ta có $\sigma_{m_1}(x, y) = (-y, -x)$ và $\sigma_{m_2}(x, y) = (1 - y, 1 - x)$, nên $\sigma_{m_2} \sigma_{m_1} = \tau_{(1, 1)}$. Vậy $f = \sigma_{m_2} \sigma_{m_1} \sigma_\ell$. Mỗi phép phản xạ có định thức $-1$, và phần tuyến tính của $f$ cũng vậy, nên một tích của $k$ phép phản xạ bằng $f$ có $k$ lẻ. Một phép phản xạ đơn lẻ có điểm cố định, còn $f$ thì không có. Vậy cần ba phép phản xạ. (@sec:ipl-reflections, @sec:ipl-classification và @sec:ipl-composition.)
14. Ánh xạ $A$ quay mặt cầu một góc $90^\circ$ quanh trục $e_3$ và phản xạ nó qua đường xích đạo $x_3 = 0$. Gọi $\sigma_a$ là phép phản xạ qua mặt phẳng $x_2 = 0$, nên $\sigma_a(x) = (x_1, -x_2, x_3)$, và gọi $\sigma_b$ là phép phản xạ qua mặt phẳng $x_1 = x_2$, nên $\sigma_b(x) = (x_2, x_1, x_3)$. Khi đó $\sigma_b \sigma_a e_1 = e_2$, $\sigma_b \sigma_a e_2 = \sigma_b(-e_2) = -e_1$ và $\sigma_b \sigma_a e_3 = e_3$, nên $\sigma_b \sigma_a$ là phép quay một góc $90^\circ$. Với $\sigma_3(x) = (x_1, x_2, -x_3)$ ta có $A = \sigma_3 \sigma_b \sigma_a$. Như ở Câu 13, $\det A = -1$, và $A$ không giữ cố định điểm nào của $S^2$, vì các trị riêng của nó là $i$, $-i$ và $-1$. Vậy cần ba phép phản xạ. (@sec:sph-isometries.)
15. Với $\cosh \ln 2 = 5/4$ và $\sinh \ln 2 = 3/4$, ma trận $A = r_{e_2} B_{\ln 2}$ có các hàng $(5/4, 0, 3/4)$, $(0, -1, 0)$ và $(3/4, 0, 5/4)$. Các điểm của đường thẳng $x_2 = 0$ là $p(s) = (\sinh s, 0, \cosh s)$. Khi đó $B_{\ln 2}\, p(s) = p(s + \ln 2)$ và $r_{e_2}$ giữ cố định $p(s)$, nên $A\, p(s) = p(s + \ln 2)$. Một điểm cố định $x$ của $A$ có $x_2 = -x_2$, nên nó nằm trên đường thẳng này, và $A$ dời nó. Vậy $A$ không giữ cố định điểm nào, và nó là một phép đối xứng trượt dọc theo đường thẳng $x_2 = 0$. Để viết $B_{\ln 2}$ bằng các phép phản xạ, đặt $y = B_{\ln 2}\, e_3 = (3/4, 0, 5/4)$. Khi đó $\langle e_3 - y, e_3 - y \rangle = 9/16 - 1/16 = 1/2$, nên $r_n$ với $n = \sqrt{2}\, (3/4, 0, 1/4)$ hoán đổi $e_3$ và $y$, và $r_{e_1}$ giữ cố định $e_3$. Vậy $G = B_{\ln 2}^{-1} r_n r_{e_1}$ có định thức $1$ và giữ cố định $e_3$ và $e_2$, nên nó là một phép quay $R_\theta$ giữ cố định $e_2$, và $G = I$. Vậy $B_{\ln 2} = r_n r_{e_1}$ và $A = r_{e_2} r_n r_{e_1}$. Như trước, $\det A = -1$ và $A$ không giữ cố định điểm nào, nên cần ba phép phản xạ. (@sec:hyb-lorentz-group và @sec:hyb-classification.)
