---
title: "Những gì đã biết"
source: content/F11-homotopy-type-theory/11-structure-identity-principle/09-sipr-known.md
source_hash: "71727ceb"
translator: agent
reviewed_by: ""
---

Chương này đã chứng minh nguyên lý đồng nhất cấu trúc cho các khái niệm cấu trúc chuẩn trên một phạm trù đơn trị. Các nhóm, các vị nhóm, các magma, các thứ tự bộ phận và các không gian tôpô là các trường hợp của nó. Mục này cho biết nguyên lý đi xa đến đâu trong các tài liệu, và các thư viện chứng minh có những gì về nó. Không chứng minh nào của chương này dùng một kết quả của mục này.

## Cấu trúc với dữ liệu bậc cao

Một khái niệm cấu trúc chuẩn đặt một tập hợp $P(x)$ các dữ liệu lên mỗi vật. Các cấu xạ của nó tôn trọng dữ liệu theo một mệnh đề $H(f)$. Vậy nó mô tả các cấu trúc ở một bậc: các tập hợp có các phép toán và các tính chất. Bản thân một phạm trù không phải là một cấu trúc như vậy, vì các cấu xạ của nó tạo thành các tập hợp chứ không phải các mệnh đề.

Ahrens, North, Shulman và Tsementzis đã chứng minh một dạng tổng quát, mà họ gọi là nguyên lý đơn trị [@ahrensnorthshulmantsementzis2025]. Phần tóm tắt của công trình nói rằng các cấu trúc toán học tương đương thì không thể phân biệt được. Phần tóm tắt nói rằng chứng minh áp dụng cho mọi cấu trúc dựa trên tập hợp, cấu trúc phạm trù và cấu trúc phạm trù bậc cao được định nghĩa theo lối phi đại số và dựa trên không gian. Chứng minh cũng áp dụng cho các mô hình của các lý thuyết bậc cao, chẳng hạn các không gian tôpô. Các cấu trúc được mô tả bằng các bộ ký hiệu theo lối logic bậc nhất với các loại phụ thuộc của Makkai. Mỗi bộ ký hiệu có một điều kiện đơn trị, điều kiện này tổng quát hóa điều kiện đầy đủ của Rezk cho các không gian Segal. Phần tóm tắt nói rằng công trình mở rộng các công trình trước đó về nguyên lý đồng nhất cấu trúc và về các phạm trù đơn trị. Ta phát biểu công trình này mà không chứng minh.

Rezk đưa ra các không gian Segal đầy đủ như một mô hình của lý thuyết đồng luân của các lý thuyết đồng luân [@rezk2001]. Theo các ghi chú của Chương 9 trong cuốn sách, các phạm trù đơn trị ứng với các không gian Segal đầy đủ khi ta đọc lý thuyết kiểu trong mô hình các tập đơn hình [@hottbook2013]. Đây là nguồn gốc của tên gọi *bổ sung đầy đủ Rezk*.

## Nhóm như các kiểu

Trong @sec:sipr-rezk, bổ sung đầy đủ của $\mathbf{B}G$ có một kiểu các vật là một $1$-kiểu, có một điểm $I(\star)$, và có hai điểm bất kỳ bằng nhau theo nghĩa tồn tại thuần túy. Các vòng của nó tại $I(\star)$ ứng với các phần tử của $G$. Theo phần 1 của @lem:sipr-idtoiso-laws, phép nối các vòng ứng với phép hợp thành các đẳng cấu theo thứ tự ngược lại, nên $g \mapsto g^{-1}$ biến phép nối thành phép nhân của $G$. Vậy một nhóm cho một $1$-kiểu có điểm gốc, trong đó hai điểm bất kỳ bằng nhau theo nghĩa tồn tại thuần túy, và các vòng của nó tạo thành một nhóm đẳng cấu với $G$. Buchholtz, van Doorn và Rijke bắt đầu từ các kiểu như vậy, mà họ gọi là kiểu liên thông có điểm gốc, và định nghĩa một nhóm là kiểu các vòng của một kiểu như thế [@buchholtzvandoornrijke2018]. Họ cũng nghiên cứu các nhóm bậc cao, sinh ra từ các kiểu ở các bậc cao hơn.

## Các thư viện

Ngày 29 tháng 12 năm 2026, chúng tôi đã mở hai thư viện toán học đơn trị.

1. UniMath là một thư viện cho trợ lý chứng minh Rocq, với mục đích hình thức hóa toán học theo quan điểm đơn trị [@unimath2026]. Tệp `CategoryTheory/RezkCompletions/Construction.v` của nó dựng bổ sung đầy đủ Rezk như một phạm trù đơn trị. Tệp này chứng minh rằng hàm tử vào bổ sung đầy đủ là đầy đủ và trung thành, đồng thời toàn ánh cốt yếu, và có tính chất phổ dụng.
2. agda-unimath là một thư viện cộng đồng về toán học đơn trị trong trợ lý chứng minh Agda [@agdaunimath2026]. Nó có một tệp `foundation/structure-identity-principle.lagda.md` về các kiểu đồng nhất của các kiểu $\Sigma$, và một tệp `category-theory/categories.lagda.md` về các phạm trù đơn trị.

Cả hai thư viện đều giả thiết tiên đề đơn trị, như chương này.

## Phần tiếp theo

Chương 12 chuyển sang Lean và thư viện Mathlib của nó. Trong Lean, một chứng minh của $a = b$ nằm trong vũ trụ các mệnh đề, và hai chứng minh bất kỳ của nó đều bằng nhau. Vậy một đường giữa các vật không mang dữ liệu nào. Mathlib có các phạm trù, các đẳng cấu trong một phạm trù (`CategoryTheory.Iso`) và các đẳng cấu nhóm (`MulEquiv`). Nó không thể phát biểu @thm:sipr-principle hoặc @cor:sipr-groups với nội dung của chúng. Ở đó $G = H$ là một mệnh đề, nhưng nói chung các đẳng cấu $G \cong H$ tạo thành một tập hợp có nhiều hơn một phần tử. Lý thuyết phạm trù cổ điển, với các hàm tử, các phép biến đổi tự nhiên, các phép liên hợp và bổ đề Yoneda, nằm trong F6, Lý thuyết phạm trù.

::: check chk:sipr-known

1. Vì sao một tiền phạm trù không phải là một cấu trúc theo nghĩa của @def:sipr-notion-of-structure trên $\mathsf{Set}_i$?
2. Cho $G := \mathbb{Z}/2$. Điểm $I(\star)$ của bổ sung đầy đủ của $\mathbf{B}G$ có bao nhiêu vòng?
3. Trong Lean, vì sao không thể có một tương đương giữa $G = H$ và các đẳng cấu của hai nhóm mà giữa chúng có hai đẳng cấu?
:::
