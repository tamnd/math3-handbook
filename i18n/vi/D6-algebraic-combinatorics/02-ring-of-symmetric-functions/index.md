---
title: "Đa thức đối xứng và vành các hàm đối xứng"
source: content/D6-algebraic-combinatorics/02-ring-of-symmetric-functions/index.md
source_hash: "525649cb"
translator: agent
reviewed_by: ""
---

Một đa thức nhiều biến là đối xứng nếu nó không đổi khi ta đổi chỗ các biến. Các hệ số của mỗi đa thức một biến, khi được viết theo các nghiệm của đa thức đó, là các đa thức như vậy. Chương này xây dựng một vành cho mọi số biến cùng một lúc, đó là vành $\Lambda$ các hàm đối xứng. Chương tìm bốn cơ sở của vành này, một phép đối hợp và hai cách biến các phần tử của vành thành các chuỗi một biến. Sau đó chương thêm một phép toán thứ ba, phép plethysm. Các bảng Young của Chương 1 trở lại trong Chương 4, ở đó chúng cho cơ sở quan trọng nhất.

::: figure fig:symf-roots {fig=d6-symf-roots width=0.8}
Bên trái: các nghiệm $a$, $b$, $c$ của $x^3 - x - 1$ và các lũy thừa của $b$ và $c$ đến lũy thừa bậc mười. Các lũy thừa này quay quanh $0$ và đến gần $0$ hơn sau mỗi bước. Bên phải: các số nguyên $p_k = a^k + b^k + c^k$ (các chấm) và các số thực $a^k$ (các cột) với $k = 1, \dots, 10$.
:::

## Mục tiêu

Sau chương này, bạn có thể:

- viết một đa thức đối xứng theo các đa thức đối xứng sơ cấp, và giải thích vì sao các hệ số là số nguyên;
- chuyển qua lại giữa các cơ sở $m_\lambda$, $e_\lambda$, $h_\lambda$ và $p_\lambda$, và cho biết mỗi phép đổi cơ sở đúng trên vành nào;
- dùng phép đối hợp $\omega$, các hằng đẳng thức Newton và các số $z_\lambda$ trong các phép tính;
- tính phép đặc biệt hóa chính và phép đặc biệt hóa mũ của một hàm đối xứng;
- tính một phép plethysm $f[g]$, và cho biết khi nào nó giống với việc đặt các đơn thức vào chỗ các biến.

## Kiến thức cần có

Bạn cần các [[integer-partition|phân hoạch]], các [[conjugate-partition|phân hoạch liên hợp]] của chúng (@def:integer-partition, @def:conjugate-partition) và các [[formal-power-series|chuỗi lũy thừa hình thức]] (@def:formal-power-series) từ D1. Từ A8, bạn cần [[dominance-order|thứ tự trội]] (@def:symr-dominance). Từ D2, bạn cần các [[sign-reversing-involution|phép đối hợp đổi dấu]] (@thm:invol-signed-sum), các [[gaussian-binomial|hệ số nhị thức Gauss]] và [[cycle-index|chỉ số chu trình]] (@def:pol-cycle-index). Từ A3 và A4, bạn cần [[symmetric-group|nhóm đối xứng]] và các [[ring-homomorphism|đồng cấu vành]]. Chương 1 cho ngôn ngữ của các phân hoạch. Chương này chứng minh mọi sự kiện về đa thức đối xứng mà nó dùng, nên bạn không cần lý thuyết Galois.
