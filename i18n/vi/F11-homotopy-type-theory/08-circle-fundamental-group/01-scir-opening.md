---
title: "Đếm số vòng"
source: content/F11-homotopy-type-theory/08-circle-fundamental-group/01-scir-opening.md
source_hash: "5d8cd575"
translator: agent
reviewed_by: ""
---

Một ngọn tháp có cầu thang xoắn quanh một cây cột ở giữa. Bạn đi lên trọn ba vòng, rồi đi xuống trọn năm vòng, rồi đi lên một vòng. Bạn đang ở đâu? Bạn có thể đếm số vòng, $3 - 5 + 1 = -1$, và bạn ở dưới chỗ xuất phát một tầng. Bạn cũng có thể nhìn số tầng ghi trên tường. Hai câu trả lời trùng nhau, và đọc số tầng thì dễ hơn.

Bây giờ hãy nhìn cầu thang từ trên xuống. Bóng của nó trên mặt đất là một đường tròn, và chuyến đi của bạn in một vòng lên đường tròn đó. Vòng này quay ba lần theo một chiều, năm lần theo chiều kia, rồi thêm một lần theo chiều đầu. Cái bóng không cho bạn biết bạn đã đi được bao xa. Nhưng nếu bạn nâng vòng trở lại cầu thang, từng bước một, thì tầng mà bạn dừng lại cho biết tổng số vòng, sau khi trừ các vòng ngược chiều. @fig:scir-spiral vẽ cầu thang ở phía trên cái bóng của nó.

Hai vòng trên đường tròn chỉ khác nhau ở một đoạn đi rồi quay lại, chẳng hạn một vòng tiến và một vòng lùi, thì kết thúc ở cùng một tầng. Một vòng tiến đúng một lần thì không bao giờ kết thúc ở tầng xuất phát. Vậy các tầng đếm các vòng, chỉ sai khác một phép biến dạng, và chúng cho thấy không thể biến dạng vòng quay một lần thành vòng hằng.

Chương này làm điều tương tự trong lý thuyết kiểu. Đường tròn $S^1$ của Chương 6 có một điểm $\mathrm{base}$ và một vòng $\mathrm{loop}$. Cầu thang là một họ kiểu trên $S^1$ với thớ là các số nguyên, và đi một lượt dọc theo $\mathrm{loop}$ đưa mỗi tầng lên một tầng. Tính đơn trị cho phép ta dựng họ này, vì một đường trong vũ trụ là một tương đương, và ở đây đó là hàm liền sau của $\mathbb{Z}$. Nâng một vòng là vận chuyển dọc theo nó, và tầng mà đường nâng dừng lại là số vòng quấn.

Kết quả là $(\mathrm{base} = \mathrm{base}) \simeq \mathbb{Z}$. Kết quả này nói nhiều hơn định lý cổ điển, vì nó nói về chính các đường chứ không phải về các lớp vòng. Trong Chương 6, ta chỉ biết rằng $\mathrm{loop} \neq \mathrm{refl}$. Bây giờ ta có tất cả các vòng: mỗi vòng là một lũy thừa $\mathrm{loop}^n$ của $\mathrm{loop}$ với đúng một số nguyên $n$.

::: check chk:scir-opening

1. Bạn đi lên hai vòng, đi xuống hai vòng, rồi đi lên một vòng. Bạn dừng ở tầng nào?
2. Hai chuyến đi kết thúc ở cùng một tầng. Chúng có in cùng một vòng lên cái bóng không?
3. Trong lý thuyết kiểu của cuốn sách này, đường nào trong vũ trụ đưa mỗi tầng lên một tầng?
:::
