---
title: "Hàm tử điểm"
source: content/G13-schemes/12-functor-of-points/index.md
source_hash: "8c713d81"
translator: agent
reviewed_by: ""
---

Phương trình $x^2 + y^2 = 1$ có nghiệm trong mọi vành. Trên $\mathbb{R}$ các nghiệm tạo thành một đường tròn. Trên $\mathbb{F}_{13}$ có $12$ nghiệm, và trên $\mathbb{Z}/8$ có $16$ nghiệm (@fig:fop-opening). Một công thức chỉ gồm các tổng và các tích cộng hai góc trên đường tròn thực. Cũng công thức ấy kết hợp hai nghiệm trong mỗi vành khác. Nó không bao giờ hỏi ta đang ở trong vành nào.

::: figure fig:fop-opening {fig=g13-fop-opening width=0.95}
Các nghiệm của $x^2 + y^2 = 1$ trong ba vành: các số thực, trường có $13$ phần tử, và $\mathbb{Z}/8$. Một chương trình đã tìm ra $12$ điểm và $16$ điểm này.
:::

Vậy “đường tròn” là gì? Chương 3 đã cho một câu trả lời: một không gian với một bó các hàm, được dán từ phổ của các vành. Chương này cho câu trả lời thứ hai. Đường tròn là quy tắc gửi mỗi vành đến tập nghiệm trong vành đó. Ta chứng minh rằng quy tắc này biết mọi điều về lược đồ, và rằng cho một cấu xạ giữa các lược đồ cũng là cho một họ các ánh xạ giữa các tập nghiệm.

Sau đó ta đảo ngược câu hỏi. Một quy tắc có trước, và ta đi tìm một lược đồ. Lược đồ nào có các điểm là các mặt phẳng trong một không gian $4$ chiều, hay các ma trận khả nghịch, hay các tập gồm $n$ điểm trên một đường thẳng? Ta cần một phép thử cho biết một quy tắc đến từ một lược đồ. Phép thử nói rằng: các phần tử của quy tắc dán được với nhau, và nó được phủ bởi các mảnh đến từ các lược đồ.

## Mục tiêu

Sau chương này, bạn có thể:

- mô tả một lược đồ và một cấu xạ bằng các điểm với giá trị trong các vành;
- quyết định xem một quy tắc trên các vành hay các lược đồ có phải là một bó Zariski hay không, và chứng minh rằng nó đến từ một lược đồ;
- dựng các không gian xạ ảnh, các lược đồ Grassmann và các phân thớ xạ ảnh từ quy tắc mà chúng biểu diễn;
- tính các không gian tiếp xúc bằng các số đối ngẫu, cho các phương trình, cho các nhóm ma trận và cho các lược đồ Grassmann;
- làm việc với các lược đồ nhóm như $\operatorname{GL}_n$, các căn của đơn vị và hạt nhân của ánh xạ Frobenius;
- mô tả các họ điểm trên một đường thẳng bằng các đa thức, và nói một lược đồ Hilbert là gì;
- giải thích vì sao các phân thớ đường, và các đối tượng có tự đẳng cấu, thường không có không gian nào phân loại chúng.

## Kiến thức cần có

Bạn cần [[yoneda-lemma|bổ đề Yoneda]] và các [[representable-functor|hàm tử biểu diễn được]] (F6, Chương 4). @sec:fop-opening, @sec:fop-yoneda và @sec:fop-zariski dùng các Chương 1 đến 4 của cuốn sách này. Các mục sau dùng các cấu xạ riêng (Chương 6), cùng các phân thớ đường và các ánh xạ đến không gian xạ ảnh (Chương 9). Chúng cũng dùng các cấu xạ trơn (Chương 10) và các họ phẳng (Chương 11). Các đa tạp Grassmann của G7, Chương 10, là một sự chuẩn bị tốt cho @sec:fop-grassmannian.
