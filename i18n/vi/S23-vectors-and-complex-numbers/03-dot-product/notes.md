---
title: Ghi chú
source: content/S23-vectors-and-complex-numbers/03-dot-product/notes.md
source_hash: "3645a236"
translator: agent
reviewed_by: ""
---

## Lịch sử

Tích vô hướng ra đời từ các quaternion của William Rowan Hamilton, năm 1843. Hamilton nhân hai vectơ như nhân hai quaternion, và tích có hai phần. Phần số chính là tích vô hướng với dấu trừ phía trước, còn phần vectơ là tích có hướng của Chương 5 [@crowe1967]. Hermann Grassmann, một cách độc lập, đã định nghĩa một tích trong của hai đoạn thẳng có hướng trong công trình năm 1844 của ông [@crowe1967].

Vào những năm 1880, Josiah Willard Gibbs tách tích của Hamilton thành hai tích riêng để dùng trong vật lý. Ông viết tích thứ nhất bằng một dấu chấm và gọi nó là tích trực tiếp [@crowe1967]. Oliver Heaviside cũng làm như vậy trong các công trình về điện của ông. Ký hiệu $\mathbf{u} \cdot \mathbf{v}$ là của Gibbs.

## Đi tiếp từ đây

Chương 4 dùng một vectơ vuông góc với một đường thẳng, gọi là vectơ pháp tuyến, để viết phương trình của đường thẳng, và dùng hình chiếu để tính khoảng cách từ một điểm bất kỳ đến một đường thẳng. Chương 5 mở rộng tích vô hướng cho ba thành phần, với cùng các quy tắc và cùng công thức tính góc. Ở Chương 7, tích vô hướng lại xuất hiện bên trong tích của hai số phức.

Trong A1 Đại số tuyến tính, tích vô hướng của hai dãy $n$ số là $u_1 v_1 + u_2 v_2 + \dots + u_n v_n$. Độ dài và góc được định nghĩa từ tích này, và @rem:dot-bound trở thành bất đẳng thức Cauchy-Schwarz với một chứng minh không cần hình vẽ. Hình chiếu của @def:dot-projection được mở rộng thành hình chiếu lên một mặt phẳng hoặc một không gian lớn hơn, và đó là công cụ chính của phương pháp bình phương tối thiểu để tìm đường thẳng khớp với dữ liệu.

Trong thư viện Lean của sách này, tích vô hướng là tích trong của Mathlib, viết là $\langle \mathbf{u}, \mathbf{v} \rangle$. Các quy tắc của @prop:dot-rules là các tiên đề của một không gian tích trong.

## Sách khác

Strang [@strang2023, Mục 1.2] mở đầu đại số tuyến tính bằng độ dài và tích vô hướng, và chứng minh công thức tính góc theo một cách khác. Strang và Herman [@strang2016, Mục 2.3] đưa ra nhiều ví dụ về công và hình chiếu lấy từ vật lý. Hefferon [@hefferon2020, Chương Một, Mục II] định nghĩa độ dài và góc cho các vectơ có số thành phần bất kỳ. Rusczyk [@rusczyk2009] có những bài toán khó trong đó tích vô hướng được dùng để chứng minh các sự kiện hình học. Coxeter và Greitzer [@coxeter1967] chứng minh định lý về các đường cao của tam giác mà không dùng vectơ.
