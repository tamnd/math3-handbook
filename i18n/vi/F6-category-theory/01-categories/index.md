---
title: Phạm trù từ nhóm, vành, không gian và thứ tự
source: content/F6-category-theory/01-categories/index.md
source_hash: "af910c91"
translator: agent
reviewed_by: ""
---

Bốn định lý từ bốn cuốn sách trước có cùng một hình vẽ (@fig:cat-opening). Một hàm từ một tập $S$ vào một nhóm mở rộng được thành đúng một đồng cấu từ nhóm tự do $F(S)$. Một đồng cấu vành từ $R$ cùng với một phần tử được chọn mở rộng được thành đúng một đồng cấu vành từ $R[x]$. Hai ánh xạ liên tục vào $X$ và vào $Y$ ghép lại thành đúng một ánh xạ liên tục vào $X \times Y$. Hai quan hệ $a \le c$ và $b \le c$ cho $a \vee b \le c$. Trong mỗi hình, một số mũi tên được cho trước, và có một mũi tên nét đứt tồn tại và duy nhất.

::: figure fig:cat-opening {fig=f6-cat-opening width=1}
Bốn tính chất phổ dụng được vẽ bằng mũi tên. (a) Nhóm tự do của A3. (b) Vành đa thức của A4. (c) Tích các không gian của G1. (d) Cận trên nhỏ nhất trong một tập sắp thứ tự bộ phận của F1. Trong mỗi hình, các mũi tên nét liền được cho trước, và mũi tên nét đứt là mũi tên tồn tại và duy nhất. Chương trình kiểm tra từng tính chất trên một trường hợp nhỏ, chẳng hạn phép thế giá trị tại $3$ từ $\mathbb{Z}[x]$ đến $\mathbb{Z}/7$.
:::

Bốn chứng minh trong các cuốn sách trước tách rời nhau, và mỗi chứng minh dùng các phần tử của các vật của nó: các từ theo các phần tử sinh, các hệ số, các điểm, các số. Các hình vẽ không dùng phần tử nào. Chúng chỉ dùng các mũi tên và phép hợp thành các mũi tên. Chương này dựng nên ngôn ngữ trong đó một hình vẽ như vậy là một phát biểu: một phạm trù là một hệ gồm các vật và các mũi tên, với một phép hợp thành có tính kết hợp và các mũi tên đồng nhất. Các nhóm và các đồng cấu tạo thành một phạm trù, và các vành, các không gian vectơ, các không gian tôpô và các tập sắp thứ tự bộ phận cũng vậy. Một nhóm, một tập sắp thứ tự bộ phận và các ma trận trên một trường, mỗi thứ riêng lẻ cũng là một phạm trù, và các phạm trù nhỏ này là những ví dụ đầu tiên mà bạn có thể kiểm tra bằng tay.

Sau đó chương xét các khái niệm đầu tiên mà một phạm trù định nghĩa chỉ bằng mũi tên. Một đẳng cấu là một mũi tên có nghịch đảo, và khái niệm này cho lại các song ánh, các đẳng cấu nhóm, các đẳng cấu tuyến tính và các phép đồng phôi. Đơn cấu và toàn cấu là các mũi tên giản ước được, ở bên trái hoặc ở bên phải. Trong nhiều phạm trù chúng là các ánh xạ đơn ánh và các ánh xạ toàn ánh, nhưng không phải trong mọi phạm trù: phép nhúng $\mathbb{Z}$ vào $\mathbb{Q}$ giản ước được bên phải trong phạm trù các vành, dù nó không phải toàn ánh. Phạm trù đối, phạm trù tích và phạm trù lát cắt tạo ra các phạm trù mới từ các phạm trù cũ, và phạm trù đối giảm một nửa công việc của mọi chương sau. Chương kết thúc với câu hỏi về kích thước: các tập không tạo thành một tập, nên khi làm việc với phạm trù ta cần cẩn thận một chút với các lớp.

Một gói Go tên `fincat` lưu một phạm trù hữu hạn dưới dạng một bảng hợp thành. Gói này kiểm tra các tiên đề, dựng phạm trù của một tập sắp thứ tự bộ phận và của một vị nhóm, và xác định những mũi tên nào là đơn cấu, toàn cấu hoặc đẳng cấu. Các chương sau dùng lại gói này.

## Mục tiêu

Sau chương này, bạn có thể:

- kiểm tra các tiên đề của một phạm trù cho một hệ vật, mũi tên và phép hợp thành cho trước, và vẽ các tiên đề đó thành biểu đồ giao hoán;
- mô tả một vị nhóm, một nhóm, một tiền thứ tự và các ma trận trên một trường như các phạm trù, và viết bảng hợp thành của một phạm trù nhỏ;
- tìm các đẳng cấu của một phạm trù, và xác định một phạm trù có phải là một grupoit hay không;
- xác định một cấu xạ có là đơn cấu, toàn cấu, chẻ hay đẳng cấu hay không, trong các phạm trù tập hợp, nhóm, vành và không gian;
- lập phạm trù đối, phạm trù tích và phạm trù lát cắt, và dùng tính đối ngẫu để chuyển một định lý thành định lý đối ngẫu của nó;
- phân biệt phạm trù nhỏ, phạm trù nhỏ địa phương và phạm trù lớn.

## Kiến thức cần có

Từ F1, bạn cần [[function|hàm]], [[composition|hàm hợp]] và [[identity-function|hàm đồng nhất]], các ánh xạ [[injective|đơn ánh]], [[surjective|toàn ánh]] và [[bijective|song ánh]], [[partial-order|thứ tự bộ phận]] cùng [[hasse-diagram|biểu đồ Hasse]] của chúng (Chương 6), và [[least-upper-bound|cận trên nhỏ nhất]]. Từ A3, bạn cần [[group|nhóm]] và [[group-homomorphism|đồng cấu nhóm]] (A3, các Chương 1 và 3) và [[free-group|nhóm tự do]] (A3, Chương 11). Từ A4, bạn cần [[ring|vành]] và [[ring-homomorphism|đồng cấu vành]] (A4, Chương 1), [[polynomial-ring|vành đa thức]] (A4, Chương 5), [[ring-of-fractions|vành các thương]] (A4, Chương 3) và [[module|môđun]] (A4, Chương 8). Từ A1, bạn cần [[vector-space|không gian vectơ]], [[linear-map|ánh xạ tuyến tính]] và [[matrix|ma trận]] (A1, các Chương 3, 4 và 6). Từ G1, bạn cần [[topological-space|không gian tôpô]], [[continuous-map|ánh xạ liên tục]] và [[homeomorphism|phép đồng phôi]] (G1, các Chương 1 và 2), [[product-topology|tôpô tích]] (G1, Chương 3) và [[hausdorff-space|không gian Hausdorff]] (G1, Chương 5). Từ F3, bạn cần [[class-of-sets|lớp]], [[axiom-of-choice|tiên đề chọn]], [[inaccessible-cardinal|bản số không đạt tới được]] và [[universe-level|cấp vũ trụ]].
