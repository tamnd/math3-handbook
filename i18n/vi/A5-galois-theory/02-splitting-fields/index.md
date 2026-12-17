---
title: Mở rộng đại số và trường phân rã
source: content/A5-galois-theory/02-splitting-fields/index.md
source_hash: "81e1795d"
translator: agent
reviewed_by: ""
---

Đa thức $x^3 - 2$ có ba nghiệm phức: số thực $\theta = \sqrt[3]{2}$ và hai số $\omega\theta$ và $\omega^2\theta$, với $\omega = e^{2\pi i/3}$ (@fig:splf-opening). Mỗi nghiệm sinh ra một trường bậc 3 trên $\mathbb{Q}$. Ba trường này đẳng cấu với nhau, vì mỗi trường là một bản sao của $\mathbb{Q}[x]/(x^3 - 2)$. Thế nhưng mỗi trường chứa một nghiệm và thiếu hai nghiệm còn lại. Trường nhỏ nhất chứa cả ba nghiệm lớn đến đâu?

::: figure fig:splf-opening {fig=a5-splf-opening width=0.95}
Ba nghiệm của $x^3 - 2$ trong mặt phẳng phức, với $\theta = \sqrt[3]{2}$. Mỗi nghiệm sinh ra một trường bậc 3 trên $\mathbb{Q}$: $\mathbb{Q}(\theta)$ nằm trong $\mathbb{R}$, còn $\mathbb{Q}(\omega\theta)$ và $\mathbb{Q}(\omega^2\theta)$ thì không. Mỗi trường trong ba trường chứa một nghiệm. Trường nhỏ nhất chứa cả ba nghiệm là $\mathbb{Q}(\theta, \omega)$, có bậc 6.
:::

Câu trả lời là $\mathbb{Q}(\theta, \omega)$, có bậc 6, và chương này dựng các trường như vậy cho mọi đa thức. Một trường phân rã của $f$ trên $K$ là một trường sinh trên $K$ bởi mọi nghiệm của $f$. Phép dựng Kronecker của Chương 1, lặp lại một lần cho mỗi nghiệm, chỉ ra rằng trường phân rã tồn tại. Một định lý về việc mở rộng các đẳng cấu chỉ ra rằng nó là duy nhất sai khác một đẳng cấu. Cùng định lý đó đếm các tự đẳng cấu của trường phân rã giữ cố định $K$. Chúng hoán vị các nghiệm, và với $x^3 - 2$ chúng là cả sáu hoán vị của ba căn bậc ba. Các nhóm tự đẳng cấu này là chủ đề của phần còn lại của tập sách.

Mục cuối quay về công cụ lâu đời nhất của lý thuyết. Một biểu thức của các nghiệm không thay đổi khi các nghiệm được hoán vị là một đa thức của các hệ số. Đây là định lý cơ bản về đa thức đối xứng. Với định lý này, ta tính các tổng lũy thừa của các nghiệm bằng hằng đẳng thức Newton, và ta tìm một đa thức trên $\mathbb{Q}$ có nghiệm $\sqrt 2 + \sqrt[3]{3}$ dưới dạng một kết thức, mà không cần đại số tuyến tính nào trong $\mathbb{Q}(\sqrt 2, \sqrt[3]{3})$. Một gói Go viết các đa thức đối xứng theo các đa thức đối xứng sơ cấp và tính các kết thức với các số hữu tỉ chính xác.

## Mục tiêu

Học xong chương này, bạn có thể:

- tìm trường phân rã của một đa thức trên $\mathbb{Q}$ hoặc trên một trường hữu hạn, và tính bậc của nó;
- mở rộng một đẳng cấu trường tới một mở rộng đơn và tới một trường phân rã, và đếm các mở rộng đó;
- liệt kê các tự đẳng cấu của một trường phân rã nhỏ như các hoán vị của các nghiệm, chẳng hạn với $\mathbb{Q}(\sqrt 2, \sqrt 3)$ và $\mathbb{Q}(\sqrt[3]{2}, \omega)$;
- viết một đa thức đối xứng theo các đa thức đối xứng sơ cấp, và tính các tổng lũy thừa của các nghiệm bằng hằng đẳng thức Newton;
- tính một kết thức, và dùng nó để tìm một đa thức có nghiệm $\alpha + \beta$.

## Kiến thức cần có

Từ Chương 1 bạn cần [[field-extension|mở rộng trường]], [[algebraic-degree|bậc]] và [[element-minimal-polynomial|đa thức tối tiểu]] của một phần tử đại số, và cấu trúc $K(\alpha) \cong K[x]/(m_\alpha)$. Từ A4 bạn cần [[adjoined-root|nghiệm ghép thêm]] (Chương 2), [[ring-isomorphism|đẳng cấu vành]] và [[multivariate-polynomial-ring|đa thức nhiều biến]] (Chương 5). Từ A3 bạn cần [[symmetric-group|nhóm đối xứng]], [[klein-four-group|nhóm bốn Klein]] và [[automorphism|tự đẳng cấu]]. Từ A1 bạn cần [[determinant|định thức]]. Từ S15 bạn cần [[vieta-formulas|hệ thức Vi-ét]] và [[symmetric-expression|biểu thức đối xứng]] của hai nghiệm của một phương trình bậc hai.
