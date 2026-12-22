---
title: "Phân tích nguyên sơ"
source: content/A7-commutative-algebra/04-primary-decomposition/index.md
source_hash: "351f2d09"
translator: agent
reviewed_by: ""
---

Trong $\mathbb{Z}$, mọi iđêan $(n)$ với $n \ge 2$ là giao của các lũy thừa nguyên tố, và các mảnh là duy nhất: $(360) = (8) \cap (9) \cap (5)$. A4 đã chứng minh rằng một iđêan của một vành Noether vẫn là giao của các iđêan nguyên sơ. Nhưng trong $k[x, y]$, iđêan $(x^2, xy)$ bằng $(x) \cap (x^2, y)$ và cũng bằng $(x) \cap (x^2, y + x)$. Tập không điểm của nó là đường thẳng $x = 0$, và mảnh thứ hai là một điểm béo tại gốc tọa độ có thể hướng theo nhiều hướng (@fig:pdec-opening). Vậy iđêan quyết định được những gì?

::: figure fig:pdec-opening {fig=a7-pdec-opening width=0.6}
Tập không điểm của $(x^2, xy)$ là đường thẳng $x = 0$, được vẽ là trục đứng. Iđêan còn chứa thêm một điều kiện tại gốc tọa độ: đạo hàm theo hướng của mũi tên phải triệt tiêu tại đó. Điểm béo này là thành phần $(x^2, y)$.
:::

Câu trả lời của chương này gồm hai phần. Các căn của các mảnh được xác định bởi iđêan. Chúng là các iđêan nguyên tố liên kết, tức là các iđêan nguyên tố xuất hiện như linh hóa tử của từng phần tử của $A/I$. Chúng cho ta các ước của không và các iđêan nguyên tố tối tiểu. Các mảnh tại các iđêan nguyên tố tối tiểu cũng được xác định, còn các mảnh tại các iđêan nguyên tố nhúng có thể di chuyển. Lý thuyết mở rộng cho các môđun con của một môđun Noether, và với các iđêan đơn thức, một đồng nhất thức duy nhất cho phép tính một phân tích.

## Mục tiêu

Sau chương này, bạn có thể:

- quyết định một iđêan có nguyên sơ hay không, và dùng lũy thừa ký hiệu $\mathfrak{p}^{(n)}$ khi một lũy thừa của một iđêan nguyên tố không nguyên sơ;
- làm cho một phân tích nguyên sơ trở thành tối tiểu, và chứng minh rằng các căn của nó chỉ phụ thuộc vào iđêan;
- tìm các iđêan nguyên tố liên kết của một môđun như $\mathbb{Z}/12$ hoặc $k[x, y]/(x^2, xy)$, và đọc ra các ước của không của nó;
- phân biệt iđêan nguyên tố cô lập với iđêan nguyên tố nhúng, và chỉ ra những thành phần nào của một phân tích là duy nhất;
- phân tích các môđun con của một môđun hữu hạn sinh trên một vành Noether;
- phân tích một iđêan đơn thức như $(xy, xz, yz)$ bằng cách tách các phần tử sinh, bằng tay hoặc bằng chương trình.

## Kiến thức cần có

Từ A4 bạn cần các [[primary-ideal|iđêan nguyên sơ]] cùng định lý Lasker-Noether, các [[noetherian-ring|vành Noether]], các [[noetherian-module|môđun Noether]] và các [[monomial-ideal|iđêan đơn thức]] (Chương 11). Từ A4 bạn cũng cần các [[zero-divisor|ước của không]] (Chương 1) và [[unique-factorization-domain|sự phân tích duy nhất]] (Chương 4). Từ A2 bạn cần các [[short-exact-sequence|dãy khớp ngắn]] (Chương 2). Từ quyển này bạn cần [[radical-ideal|căn]], các [[minimal-prime-ideal|iđêan nguyên tố tối tiểu]] và các [[irreducible-component|thành phần bất khả quy]] (Chương 1). Bạn cũng cần [[ring-localization|địa phương hóa]] tại một iđêan nguyên tố cùng với [[module-support|giá]] và [[module-annihilator|linh hóa tử]] của một môđun (Chương 2), và các điều kiện dây chuyền của Chương 3.
