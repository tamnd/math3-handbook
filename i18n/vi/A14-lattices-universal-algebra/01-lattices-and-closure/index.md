---
title: "Dàn, bao đóng và điểm bất động"
source: content/A14-lattices-universal-algebra/01-lattices-and-closure/index.md
source_hash: "c30534bd"
translator: agent
reviewed_by: ""
---

Các nhóm con của một nhóm, các không gian con của một không gian vectơ, các tập đóng của một không gian và các quan hệ tương đương trên một tập là bốn họ có cùng một hình dạng. Mỗi họ được sắp thứ tự theo quan hệ bao hàm. Mỗi cặp thành viên có một thành viên nhỏ nhất ở trên cả hai và một thành viên lớn nhất ở dưới cả hai. Ở ba trong các họ đó, thành viên nhỏ nhất ở trên cả hai thường không phải là hợp. Chương này biến hình dạng đó thành định nghĩa của dàn. Sau đó chương chứng minh định lý Knaster và Tarski về điểm bất động, và chỉ ra cách các quy tắc bao đóng và các quan hệ giữa hai tập tạo ra các dàn đầy đủ. @fig:ltc-opening cho thấy bốn họ.

::: figure fig:ltc-opening {fig=a14-ltc-opening width=0.83}
Bốn họ, sắp thứ tự theo quan hệ bao hàm, với thành viên nhỏ nhất ở dưới cùng và thành viên lớn nhất ở trên cùng. Hàng trên: sáu nhóm con của nhóm đối xứng $S_3$, và các không gian con của mặt phẳng $\mathbb{R}^2$ với ba trong vô hạn đường thẳng của nó. Hàng dưới: các tập đóng của một tôpô trên $\{1, 2, 3\}$, và năm quan hệ tương đương trên $\{1, 2, 3\}$, mỗi quan hệ được vẽ bằng phân hoạch của nó thành các lớp.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- tính hội và giao trong các dàn ước, dàn phân hoạch, dàn nhóm con và dàn tập đóng, và chứng minh rằng định nghĩa theo thứ tự và định nghĩa đại số của dàn trùng nhau;
- quyết định xem một dàn có đầy đủ hay không, và tìm hội và giao của một dàn đầy đủ gồm các tập đóng;
- chứng minh định lý điểm bất động của Knaster và Tarski, tìm các điểm bất động nhỏ nhất bằng phép lặp, và dùng định lý này để chứng minh định lý Schröder-Bernstein;
- biến một toán tử bao đóng thành một hệ tập đóng và ngược lại, và quyết định xem một toán tử bao đóng có phải là toán tử bao đóng đại số hay không;
- tìm các phần tử compact của một dàn đầy đủ, và biểu diễn mỗi dàn đại số thành một dàn các tập đóng;
- tính các tập đóng của một phép đối cực, và xây dựng bổ sung đầy đủ Dedekind-MacNeille của một tập sắp thứ tự hữu hạn.

## Kiến thức cần có

Bạn cần [[partial-order|thứ tự bộ phận]], cận trên và [[least-upper-bound|cận trên nhỏ nhất]] (@def:partial-order, @def:least-upper-bound) từ F1. Bạn cũng cần [[power-set|tập lũy thừa]] (@def:power-set) từ F1, cùng với [[equivalence-relation|quan hệ tương đương]] và [[partition|phân hoạch]] (@thm:equivalence-partition). Các ví dụ dùng [[subgroup-lattice|dàn các nhóm con]] của một nhóm (@def:cos-subgroup-lattice) từ A3. Chúng cũng dùng bao đóng trong một không gian tôpô (@def:tsp-closure) từ G1, và [[supremum|cận trên đúng]] của một tập số thực bị chặn từ N1. @sec:ltc-knaster-tarski dùng các [[fixed-point|điểm bất động]] của một ánh xạ, và @exr:ltc-transfinite dùng các [[ordinal|số thứ tự]] và [[transfinite-recursion|đệ quy siêu hạn]] của F3.
