---
title: Hai ví dụ chi tiết
source: content/A5-galois-theory/06-galois-fundamental-theorem/05-ftgt-worked.md
source_hash: "b6d13736"
translator: agent
reviewed_by: ""
---

Định lý cơ bản biến việc tìm kiếm các trường thành một danh sách các nhóm con. Mục này thực hiện danh sách đó cho $\mathbb{Q}(\sqrt 2, \sqrt 3)$ và cho $\mathbb{Q}(\sqrt[3]{2}, \omega)$, và tìm một phần tử sinh cho mỗi trường. Mục kết thúc với $\mathbb{Q}(\zeta_7)$, một trường hợp cyclic mà Chương 7 tổng quát hóa.

## Một phần tử sinh cho mỗi trường cố định

Để gọi tên một trường $L^H$, ta muốn một phần tử sinh ra nó. Tổng trên một quỹ đạo cho các ứng viên.

Cho $L/K$ là Galois với nhóm $G$, cho $H$ là một nhóm con, và cho $\gamma \in L$. Tổng quỹ đạo của $\gamma$ dưới $H$ là
$$ \beta = \sum_{\gamma'} \gamma' , $$
trong đó $\gamma'$ chạy qua các phần tử phân biệt $h(\gamma)$, $h \in H$. Mỗi $h \in H$ hoán vị quỹ đạo, nên $h(\beta) = \beta$ và $\beta \in L^H$. Vậy $K(\beta) \subseteq L^H$, và theo @thm:ftgt-fundamental, $[L^H : K] = [G : H]$. Theo @prop:ftgt-orbit-minpoly, $[K(\beta) : K]$ là số các giá trị phân biệt $g(\beta)$ với $g \in G$. Vậy $K(\beta) = L^H$ đúng khi $\beta$ có $[G : H]$ ảnh phân biệt dưới $G$, và khi đó tích các $x - g(\beta)$ trên các ảnh này là đa thức tối tiểu của nó.

::: algorithm alg:ftgt-fixed-generator (Một phần tử sinh của một trường cố định)
1. với mỗi ứng viên $\gamma$, đơn giản nhất trước:
2. | $\beta \gets$ tổng các $h(\gamma)$ phân biệt, $h \in H$
3. | $C \gets$ các giá trị phân biệt $g(\beta)$, $g \in G$
4. | nếu $\lvert C\rvert = [G : H]$: trả về $\beta$ và $m_\beta = \prod_{c \in C}(x - c)$
:::

Gói `examples/A5/galois` làm việc với $K = \mathbb{Q}$ và với các nghiệm của một đa thức dưới dạng số phức. Nó viết mỗi ứng viên $\gamma$ như một đa thức theo các nghiệm, chẳng hạn $r_1$, $r_1r_2$ hay $r_1 + 2r_2$. Một phần tử của $G$ tác động lên $\gamma$ bằng cách hoán vị các nghiệm. Các hệ số của $m_\beta$ ra dưới dạng số dấu phẩy động và được làm tròn thành số nguyên. Điều này là chính xác với một đa thức monic trong $\mathbb{Z}[x]$, vì khi đó $\beta$ là một tổng các tích của các số nguyên đại số.

```go file=examples/A5/galois/galois.go region=orbitsum
beta := OrbitSum(H, roots, theta)      // fixed by H
conj := Conjugates(G, H, roots, theta) // the values g(beta)
if len(conj) == index {                // [Q(beta) : Q] = [G : H]
    m, err := MinPoly(conj)
    return beta, m, i, err
}
```

Một tổng quỹ đạo có thể thất bại vì nằm trong một trường nhỏ hơn $L^H$, tức là vì được nhiều phần tử hơn $H$ giữ cố định. Trường hợp cực đoan là 0: tổng ba nghiệm của $x^3 - 2$ bằng 0, nên tổng quỹ đạo của $\theta$ dưới $\langle\rho\rangle$ không cho gì. Khi điều đó xảy ra, thuật toán chuyển sang ứng viên tiếp theo. Luôn có một ứng viên thành công. Theo định lý phần tử nguyên thủy (@thm:sepn-primitive-element), có một $\gamma$ sinh ra $L$, và với $\gamma$ như vậy, các tích $\prod_{h \in H}(x - h(\gamma))$ có các hệ số sinh ra $L^H$ (@exr:ftgt-artin1944). Trong thực hành, vài ứng viên đầu tiên là đủ.

## Trường của √2 và √3

::: proposition prop:ftgt-v4 (Các trường của Q(√2, √3)) {lean="none: phát biểu liệt kê các trường trung gian của một mở rộng cụ thể của Q, một phép tính mà Mathlib không thực hiện"}
Cho $L = \mathbb{Q}(\sqrt 2, \sqrt 3)$ với nhóm $V_4 = \{1, \sigma, \tau, \sigma\tau\}$, trong đó $\sigma$ đổi dấu $\sqrt 2$ và $\tau$ đổi dấu $\sqrt 3$. Các trường trung gian của nó đúng là năm trường
$$ L = \mathbb{Q}(\sqrt 2 + \sqrt 3), \quad \mathbb{Q}(\sqrt 3) = L^{\langle\sigma\rangle}, \quad \mathbb{Q}(\sqrt 2) = L^{\langle\tau\rangle}, \quad \mathbb{Q}(\sqrt 6) = L^{\langle\sigma\tau\rangle}, \quad \mathbb{Q} . $$
Cả năm trường đều Galois trên $\mathbb{Q}$.
:::

::: proof
Theo định lý Lagrange, các nhóm con của một nhóm cấp 4 có cấp 1, 2 hoặc 4. Các nhóm con cấp 2 được sinh bởi các phần tử cấp 2, và $V_4$ có ba phần tử như vậy. Vậy $V_4$ có năm nhóm con, và theo @thm:ftgt-fundamental, $L$ có năm trường trung gian. Các trường cố định của ba nhóm con cấp 2 đã được tìm ở @ex:ftgt-fixed-sqrt. Quỹ đạo của $\sqrt 2 + \sqrt 3$ dưới $V_4$ có bốn phần tử, nên nó sinh ra $L$, với đa thức tối tiểu $x^4 - 10x^2 + 1$. Nhóm là abel, nên mọi nhóm con là chuẩn tắc, và mọi trường là Galois trên $\mathbb{Q}$ theo phần 3.
:::

@fig:ftgt-sqrt2-sqrt3-lattices vẽ cả hai dàn.

::: figure fig:ftgt-sqrt2-sqrt3-lattices {fig=a5-ftgt-sqrt2-sqrt3-lattices width=0.95}
Dàn các nhóm con của $V_4$ (trái) và dàn các trường trung gian của $\mathbb{Q}(\sqrt 2, \sqrt 3)$ (phải), vẽ sao cho mỗi nhóm con nằm ở độ cao của trường cố định của nó. Dưới mỗi trường là đa thức tối tiểu của phần tử sinh được ghi. Dàn các trường là dàn các nhóm con lộn ngược.
:::

Mệnh đề chứng minh điều mà @fig:fext-sqrt2-sqrt3-lattice của Chương 1 chỉ có thể minh họa: không có trường bậc hai thứ tư nào nằm trong $L$. Một trường bậc hai như $\mathbb{Q}(\sqrt 5)$ hay $\mathbb{Q}(\sqrt{10})$ nằm trong $L$ sẽ cần một nhóm con cấp 2 thứ tư.

## Trường của căn bậc ba của 2

::: proposition prop:ftgt-s3 (Các trường của Q(∛2, ω)) {lean="none: phát biểu liệt kê các trường trung gian của một mở rộng cụ thể của Q, một phép tính mà Mathlib không thực hiện"}
Cho $\theta = \sqrt[3]{2}$ và $L = \mathbb{Q}(\theta, \omega)$ với nhóm $S_3 = \langle\rho, \kappa\rangle$ như trong @ex:ftgt-four-groups. Sáu nhóm con và các trường cố định của chúng là
$$ \{1\} \leftrightarrow L, \quad \langle\kappa\rangle \leftrightarrow \mathbb{Q}(\theta), \quad \langle\rho\kappa\rangle \leftrightarrow \mathbb{Q}(\omega^2\theta), \quad \langle\rho^2\kappa\rangle \leftrightarrow \mathbb{Q}(\omega\theta), \quad \langle\rho\rangle \leftrightarrow \mathbb{Q}(\omega), \quad S_3 \leftrightarrow \mathbb{Q} . $$
Các trường $\mathbb{Q}$, $\mathbb{Q}(\omega)$ và $L$ là Galois trên $\mathbb{Q}$, còn ba trường bậc ba thì không.
:::

::: proof
$S_3$ có nhóm con tầm thường, ba nhóm con cấp 2 sinh bởi ba phép chuyển vị, nhóm con $A_3 = \langle\rho\rangle$ cấp 3, và chính nó. Không có nhóm con nào khác, theo định lý Lagrange và vì một nhóm con cấp 2 hoặc 3 là cyclic.

Trên các nghiệm $\theta, \omega\theta, \omega^2\theta$, phép chuyển vị $\kappa$ giữ cố định $\theta$. Tiếp theo, $\rho\kappa(\omega^2\theta) = \rho(\omega\theta) = \omega^2\theta$, nên $\rho\kappa$ giữ cố định $\omega^2\theta$, và tương tự $\rho^2\kappa$ giữ cố định $\omega\theta$. Mỗi nghiệm này có bậc 3, và mỗi nhóm con cấp 2 có chỉ số 3. Vậy theo phép đếm của @ex:ftgt-fixed-kappa, trường cố định của phép chuyển vị giữ cố định một nghiệm $r$ là $\mathbb{Q}(r)$. Tự đẳng cấu $\rho$ giữ cố định $\omega$, phần tử có bậc 2, và $A_3$ có chỉ số 2. Vậy $L^{A_3} = \mathbb{Q}(\omega)$.

Các nhóm con chuẩn tắc của $S_3$ là $\{1\}$, $A_3$ và $S_3$, và các nhóm con cấp 2 không chuẩn tắc. Phần 3 của @thm:ftgt-fundamental cho khẳng định cuối.
:::

@fig:ftgt-cbrt2-lattices vẽ sáu nhóm con cạnh sáu trường.

::: figure fig:ftgt-cbrt2-lattices {fig=a5-ftgt-cbrt2-lattices width=0.95}
Sáu nhóm con của $S_3$ (trái) và sáu trường của $\mathbb{Q}(\sqrt[3]{2}, \omega)$ (phải). Các cạnh được ghi chỉ số của một nhóm con trong nhóm con ở dưới nó, và bậc của một trường trên trường ở dưới nó. Cặp $A_3 \leftrightarrow \mathbb{Q}(\omega)$, nhóm con chuẩn tắc duy nhất khác $\{1\}$ và $S_3$ và trường duy nhất nằm thực sự giữa $\mathbb{Q}$ và $L$ mà Galois trên $\mathbb{Q}$, được vẽ bằng màu nhấn.
:::

Các tổng quỹ đạo của @alg:ftgt-fixed-generator tìm ra cùng các phần tử sinh, với vài điều bất ngờ. Dưới $\langle\rho\kappa\rangle$, nhóm hoán đổi $\theta$ và $\omega\theta$, tổng quỹ đạo của $\theta$ là
$$ \theta + \omega\theta = (1 + \omega)\theta = -\omega^2\theta , $$
phần tử sinh ra $\mathbb{Q}(\omega^2\theta)$ với đa thức tối tiểu $x^3 + 2$. Gói thử trước các ứng viên được $H$ giữ cố định, nên với $\langle\rho\kappa\rangle$ nó trả về $\omega^2\theta$, một nghiệm của $x^3 - 2$. Dưới $A_3$, tổng quỹ đạo của $\theta$ là $\theta + \omega\theta + \omega^2\theta = 0$, không sinh ra gì. Các ứng viên tiếp theo khá hơn: $\theta^2 \cdot \omega\theta = 2\omega$ được $\rho$ giữ cố định, với đa thức tối tiểu $x^2 + 2x + 4$. Với toàn bộ trường, gói tìm ra $\theta + 2\omega\theta = (1 + 2\omega)\theta = \sqrt{-3}\,\theta$, với đa thức tối tiểu $x^6 + 108$. Vậy $L = \mathbb{Q}(\sqrt{-3}\,\sqrt[3]{2})$.

## Một ví dụ cyclic

Với $L = \mathbb{Q}(\zeta)$ và $\zeta = e^{2\pi i/7}$, nhóm $G \cong (\mathbb{Z}/7)^\times$ là cyclic cấp 6. Một nhóm cyclic có một nhóm con cho mỗi cấp chia hết cấp của nó: ở đây là $\{1\}$, $\{1, 6\}$, $\{1, 2, 4\}$ và $G$, khi viết $a$ thay cho $\sigma_a$. Các tổng quỹ đạo của $\zeta$ dưới chúng là
$$ \zeta, \qquad \zeta + \zeta^6 = 2\cos\frac{2\pi}{7}, \qquad \zeta + \zeta^2 + \zeta^4 = \frac{-1 + \sqrt{-7}}{2}, \qquad \zeta + \zeta^2 + \dots + \zeta^6 = -1 . $$
Mỗi tổng trong ba tổng đầu có số liên hợp bằng chỉ số của nhóm con tương ứng. Vậy $L$ có đúng hai trường nằm thực sự giữa $\mathbb{Q}$ và $L$: trường bậc ba thực $\mathbb{Q}(\cos(2\pi/7))$ của @prop:rcc-heptagon và trường bậc hai $\mathbb{Q}(\sqrt{-7})$ (@fig:ftgt-zeta7-preview).

::: figure fig:ftgt-zeta7-preview {fig=a5-ftgt-zeta7-preview width=0.9}
Bốn nhóm con của $(\mathbb{Z}/7)^\times$, một nhóm cyclic cấp 6, và bốn trường của $\mathbb{Q}(\zeta)$ với $\zeta = e^{2\pi i/7}$. Nhóm con $\{1, 6\}$ sinh bởi phép liên hợp phức, và trường của nó là $\mathbb{Q}(\zeta + \zeta^{-1})$, có bậc 3. Nhóm con $\{1, 2, 4\}$ gồm các số chính phương có trường $\mathbb{Q}(\sqrt{-7})$, có bậc 2.
:::

Chương 7 làm điều tương tự cho mọi $n$: $\operatorname{Gal}(\mathbb{Q}(\zeta_n)/\mathbb{Q}) \cong (\mathbb{Z}/n)^\times$, và các tổng quỹ đạo của $\zeta_n$, tức là các chu kỳ Gauss, sinh ra các trường cố định.

::: check chk:ftgt-worked
1. Tìm tổng quỹ đạo của $\sqrt 2 + \sqrt 3$ dưới $\langle\sigma\rangle$ trong $\mathbb{Q}(\sqrt 2, \sqrt 3)$. Nó sinh ra trường nào?
2. Chỉ ra rằng $\theta + \omega\theta$ là một nghiệm của $x^3 + 2$.
3. Trong $\mathbb{Q}(\zeta_7)$, nhóm con nào giữ cố định $\sqrt{-7}$? Nhóm con nào giữ cố định $\cos(2\pi/7)$?
:::
