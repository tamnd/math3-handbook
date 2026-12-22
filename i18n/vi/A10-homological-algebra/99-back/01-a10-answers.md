---
title: "Đáp án bài kiểm tra"
source: content/A10-homological-algebra/99-back/01-a10-answers.md
source_hash: "a8e3092f"
translator: agent
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

Đây là đáp án của @sec:a10-are-you-ready ở đầu cuốn sách. Sau mỗi đáp án, phần trong ngoặc nêu tên mục của một cuốn sách trước dạy kỹ năng đó. Nếu bạn làm sai một câu, hãy đọc mục đó rồi làm lại câu hỏi.

1. Dãy mới là $\mathbb{Z}/4 \xrightarrow{6} \mathbb{Z}/4 \to \mathbb{Z}/6 \otimes \mathbb{Z}/4 \to 0$. Tích tensor khớp phải, nên dãy khớp trừ ở $\mathbb{Z}/4$ đầu tiên. Ở đó ánh xạ là phép nhân với 6, tức phép nhân với 2 trên $\mathbb{Z}/4$, và hạt nhân của nó là $\{0, 2\}$. (A6, các Mục 5.3 và 5.4.)
2. Hạt nhân của phép nhân với 2 là $\mathbb{Z}/2$ trên mỗi nhóm trong ba nhóm, và đối hạt nhân cũng vậy. Dãy là $0 \to \mathbb{Z}/2 \to \mathbb{Z}/2 \to \mathbb{Z}/2 \to \mathbb{Z}/2 \to \mathbb{Z}/2 \to \mathbb{Z}/2 \to 0$. Ánh xạ đầu tiên là đơn ánh giữa hai nhóm có hai phần tử, nên nó là một đẳng cấu. Theo tính khớp, ánh xạ thứ hai bằng không, ánh xạ nối ở giữa là một đẳng cấu, ánh xạ thứ tư bằng không và ánh xạ cuối cùng là một đẳng cấu. (A6, Mục 2.3.)
3. Ánh xạ thứ nhất là đơn ánh, nên đồng điều tại số hạng đầu là 0. Hạt nhân của ánh xạ thứ hai sinh bởi $(1, -1)$, và ảnh của ánh xạ thứ nhất sinh bởi $(2, -2)$, nên đồng điều ở giữa là $\mathbb{Z}/2$. Ảnh của ánh xạ thứ hai là $3\mathbb{Z}$, nên đồng điều tại số hạng cuối là $\mathbb{Z}/3$. (A6, Mục 2.7.)
4. Trên $\mathbb{Z}/6$ thì có, vì $\mathbb{Z}/6 \cong \mathbb{Z}/2 \times \mathbb{Z}/3$, nên $\mathbb{Z}/2$ là một hạng tử trực tiếp của một môđun tự do. Trên $\mathbb{Z}/4$ thì không. Nếu nó xạ ảnh thì $\mathbb{Z}/4 \to \mathbb{Z}/2$ sẽ chẻ ra, và $\mathbb{Z}/4$ sẽ là $\mathbb{Z}/2 \oplus \mathbb{Z}/2$. (A6, các Mục 3.2 và 3.3.)
5. Hạt nhân của $R \to k$ là iđêan $(x)$, và nó lại đẳng cấu với $k$, vì $x$ nhân với $a + bx$ bằng $ax$. Vậy giải thức không bao giờ kết thúc: $\dots \to R \xrightarrow{x} R \xrightarrow{x} R \to k \to 0$. (A6, Mục 3.7.)
6. Nhóm $\mathbb{Q}/\mathbb{Z}$ chia được, và theo tiêu chuẩn Baer, một nhóm abel chia được là nội xạ. Nhóm Prüfer $\mathbb{Z}(2^\infty)$, gồm các lớp trong $\mathbb{Q}/\mathbb{Z}$ của các phân số có mẫu là một lũy thừa của 2, cũng chia được. Nó chứa $\mathbb{Z}/4$ như nhóm con sinh bởi $\frac14$. Cả nhóm $\mathbb{Q}/\mathbb{Z}$ cũng là một câu trả lời đúng. (A6, các Mục 7.2 và 7.3.)
7. $\mathbb{Q}$ phẳng, vì nó là một địa phương hóa của $\mathbb{Z}$, và cũng vì nó không có xoắn. Nó không xạ ảnh. Một nhóm abel xạ ảnh là một nhóm con của một nhóm tự do, và trong một nhóm abel tự do, trừ 0 ra, không phần tử nào chia được cho mọi số nguyên dương. (A6, các Mục 3.2, 7.4 và 7.5.)
8. $\mathbb{Z}/4 \otimes \mathbb{Z}/6 \cong \mathbb{Z}/2$, và $\operatorname{Hom}(\mathbb{Z}/2, \mathbb{Q}/\mathbb{Z}) \cong \mathbb{Z}/2$. Ở phía kia, $\operatorname{Hom}(\mathbb{Z}/6, \mathbb{Q}/\mathbb{Z}) \cong \mathbb{Z}/6$, và $\operatorname{Hom}(\mathbb{Z}/4, \mathbb{Z}/6)$ có hai ánh xạ, gửi 1 thành 0 và thành 3. Vậy cả hai nhóm là $\mathbb{Z}/2$. (A6, các Mục 5.3 và 6.4.)
9. Hạng là $\binom{4}{2} = 6$, với cơ sở $e_i \wedge e_j$ cho $i < j$. Vì $e_1 \wedge e_1 = e_2 \wedge e_2 = 0$ và $e_2 \wedge e_1 = -e_1 \wedge e_2$, tích bằng $-e_1 \wedge e_2 + 2 e_2 \wedge e_1 = -3\, e_1 \wedge e_2$. (A6, Mục 8.3.)
10. Một liên hợp trái bảo toàn đối giới hạn, và một đối hạt nhân là một đối giới hạn. Vậy $F$ gửi đối hạt nhân của $f$ thành đối hạt nhân của $F(f)$. Một dãy khớp $A \to B \to C \to 0$ nói rằng $C$ là đối hạt nhân của $A \to B$, nên $F(A) \to F(B) \to F(C) \to 0$ là khớp. (F6, các Mục 6.5 và 9.5.)
11. Trong phạm trù các vành, phép nhúng $\mathbb{Z} \to \mathbb{Q}$ vừa là đơn cấu vừa là toàn cấu, vì một đồng cấu vành từ $\mathbb{Q}$ được xác định khi biết các giá trị của nó trên $\mathbb{Z}$. Nó không phải là một đẳng cấu. Một ví dụ khác là phạm trù các không gian tôpô, với một song ánh liên tục có ánh xạ ngược không liên tục. (F6, các Mục 1.4, 1.5 và 9.4.)
12. Đối giới hạn là $\mathbb{Z}[\frac12]$, nhóm các phân số có mẫu là một lũy thừa của 2. Nhóm thứ $n$ đi vào nó bởi $a \mapsto a/2^n$. Các ánh xạ này tương thích với các ánh xạ của dãy, chúng là đơn ánh, và các ảnh của chúng lấp đầy cả nhóm. (F6, Mục 5.7.)
13. Lấy hai tập mở, mỗi tập có một điểm. Chúng rời nhau, nên trên một bó, hai lát cắt bất kỳ trên chúng dán lại thành một lát cắt toàn cục. Trong $P$, các lát cắt 0 và 1 không đến từ cùng một số nguyên. Ngoài ra, một bó có giá trị 0 trên tập rỗng. Bó hóa là bó hằng, có các lát cắt là các hàm hằng địa phương, nên nhóm các lát cắt toàn cục của nó là $\mathbb{Z}^2$. (F6, các Mục 12.3, 12.5 và 12.6.)
14. Nó là một toàn cấu của các bó, vì một hàm liên tục không có không điểm có một lôgarit liên tục trên một đĩa nhỏ quanh mỗi điểm. Nó không là toàn ánh trên các lát cắt trên $X$. Hàm $z$ không có lôgarit liên tục trên mặt phẳng bỏ đi 0, vì một lôgarit như vậy sẽ thay đổi $2\pi i$ sau một vòng quanh 0. (F6, các Mục 12.1 và 12.6.)
15. Một phần bù có hai phần tử, và mỗi chuyển vị trong ba chuyển vị sinh ra một phần bù. Vậy có ba phần bù, và chúng liên hợp với nhau. Trong $C_4$, nhóm con có hai phần tử là $\{0, 2\}$, và nhóm thương là $C_2$. Một phần bù sẽ có một phần tử cấp 2 nằm ngoài $\{0, 2\}$, nhưng 1 và 3 có cấp 4. (A3, các Mục 7.3 và 7.5.)
