---
title: "Hình học của các số theo Minkowski"
source: content/T2-algebraic-number-theory/05-geometry-of-numbers/index.md
source_hash: "520ecee5"
translator: agent
reviewed_by: ""
---

Một iđêan của $\mathcal{O}_K$ có thể không có phần tử sinh. Ta có thể tới gần một phần tử sinh đến mức nào? Trong @fig:geon-opening, các phần tử của một iđêan của $\mathbb{Z}[\sqrt{-5}]$ là các chấm trên mặt phẳng, mỗi hình bình hành có một diện tích cố định ứng với một chấm. Một đĩa quanh $0$ đủ lớn phải chứa một chấm khác $0$. Đĩa phải lớn đến đâu chỉ phụ thuộc vào diện tích. Vậy một hằng số dùng được cho mọi iđêan của vành.

::: figure fig:geon-opening {fig=t2-geon-opening width=0.8}
Iđêan $\mathfrak{a} = (7, 3 + \sqrt{-5})$ của $\mathbb{Z}[\sqrt{-5}]$ trong mặt phẳng phức. Ô tô bóng có diện tích $7\sqrt5$. Đĩa nhỏ nhất quanh $0$ chứa một phần tử khác có bán kính $\sqrt{14} = 3.74\ldots$. Đường tròn nét đứt bán kính $4.46\ldots$ là nơi mà lập luận của chương này bảo đảm có một phần tử.
:::

Chương này biến hình vẽ thành một định lý cho mọi trường số. Công cụ là định lý Minkowski. Một vật lồi đối xứng có thể tích đủ lớn chứa một điểm của dàn khác $0$. Trước hết ta chứng minh nó cho các dàn trong $\mathbb{R}^n$, chưa có trường số nào, và thử nó với các tổng bình phương. Sau đó tất cả các phép nhúng của một trường cùng nhau biến các iđêan của nó thành các dàn. Thể tích của một ô là căn bậc hai của biệt thức, sai khác một lũy thừa của $2$. Các kết quả là một phần tử nhỏ trong mỗi iđêan, một số nguyên tố phân nhánh trong mọi trường trừ $\mathbb{Q}$, và định lý nói rằng chỉ hữu hạn trường có một biệt thức cho trước.

## Mục tiêu

Sau chương này, bạn có thể:

- quyết định một nhóm các vectơ có phải là một dàn hay không, và tính đối thể tích từ một cơ sở hoặc từ một chỉ số;
- chứng minh bổ đề Blichfeldt và định lý Minkowski, và nói những giả thiết nào là cần;
- chọn một dàn và một tập lồi để chứng minh một khẳng định về các số nguyên;
- vẽ dàn của một iđêan bằng phép nhúng chính tắc, và tính đối thể tích của nó;
- tính cận Minkowski của một trường, và tìm một phần tử ngắn nhất của một iđêan trong một trường bậc hai ảo;
- chứng minh rằng $\lvert d_K \rvert > 1$ với $K \neq \mathbb{Q}$, và rằng chỉ hữu hạn trường có biệt thức bị chặn.

## Kiến thức cần có

Từ Chương 1 và Chương 2 của tập này, bạn cần các phép nhúng, ký số và các [[integral-basis|cơ sở nguyên]] của một trường số, và biệt thức $d_K$ như bình phương của một định thức. Từ Chương 3 và Chương 4, bạn cần [[norm-of-ideal|chuẩn của iđêan]] và sự kiện các số nguyên tố phân nhánh là các ước của $d_K$. Từ N2, bạn cần các tập [[jordan-measurable|đo được Jordan]] cùng với thể tích của chúng và các tích phân lặp (Chương 10), và phép đổi biến tuyến tính, tọa độ cực và thể tích của hình cầu (Chương 11). Từ A3, bạn cần chỉ số của một nhóm con của $\mathbb{Z}^n$ dưới dạng một định thức (Chương 8).

Nửa đầu của chương, tới hết @sec:geon-first-uses, không dùng trường số nào. Trong nửa sau, $n$ là bậc $[K : \mathbb{Q}]$, còn $r_1$ và $r_2$ là các số của ký số.
