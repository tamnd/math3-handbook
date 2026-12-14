---
title: Phương trình hai bước
source: content/S11-expressions-and-equations/06-undo-it/02-two-step-equations.md
source_hash: "2661d5cf"
translator: agent
reviewed_by: ""
---

Trong phương trình $3x + 5 = 20$, người ta đã làm hai bước với $x$. Trước hết $x$ được nhân với 3, sau đó cộng thêm 5. Kết quả là 20. @fig:und-machine vẽ hai bước này thành hai cỗ máy. Hàng trên chạy tới. Hàng dưới chạy lùi, từ 20 về $x$.

::: figure fig:und-machine {fig=s11-und-machine width=0.6}
(a) Đi tới, $x$ vào máy “nhân 3” rồi vào máy “cộng 5”, và ra 20. (b) Đi lùi, 20 vào máy “trừ 5” trước rồi vào máy “chia cho 3”, và ra 5. (c) Cùng công việc đó viết trên một dòng.
:::

Để đi lùi, bạn làm ngược bước cuối cùng trước. Hãy nghĩ đến giày và tất. Buổi sáng bạn đi tất trước, rồi mới đi giày. Buổi tối bạn cởi giày trước, rồi mới cởi tất. Phương trình cũng như vậy: bước được làm sau cùng là bước bạn làm ngược đầu tiên.

::: algorithm alg:und-two-step (Giải phương trình hai bước)
1. Tìm các bước đã làm với ẩn, theo đúng thứ tự của chúng. Dùng thứ tự thực hiện phép tính.
2. Làm ngược bước cuối cùng: làm phép toán ngược của nó ở cả hai vế.
3. Làm ngược bước đứng trước nó theo cách tương tự.
4. Thử lại đáp số trong phương trình ban đầu.
:::

Mỗi bước trong thuật toán cộng cùng một số vào hai vế, hoặc nhân hai vế với cùng một số khác 0. Theo @thm:bal-moves, mỗi bước giữ nguyên tập nghiệm. Vậy dòng cuối, $x = 5$, có cùng nghiệm với phương trình ban đầu.

::: example ex:und-two-step (Giải 3x + 5 = 20)
Các bước đi tới là “nhân 3”, rồi “cộng 5”. Làm ngược “cộng 5” trước.

$$
\begin{aligned} 3x + 5 &= 20 && \text{phương trình đã cho} \\ 3x &= 15 && \text{trừ 5 ở cả hai vế} \\ x &= 5 && \text{chia cả hai vế cho 3} \end{aligned}
$$

Thử lại: $3 \cdot 5 + 5 = 15 + 5 = 20$.
:::

Mô hình thanh cho thấy đúng hai bước đó. Trong @fig:und-bar-two, ba phần bằng nhau và một phần dài 5 tạo thành 20. Bỏ phần 5 đi, ba phần còn lại tạo thành 15. Chia 15 thành ba phần bằng nhau, mỗi phần là 5.

::: figure fig:und-bar-two {fig=s11-und-bar-two width=0.55}
(a) Ba phần $x$ và một phần $5$ tạo thành $20$. (b) Bỏ phần $5$, ba phần còn lại tạo thành $15$. (c) Một trong ba phần bằng nhau của $15$ là $5$.
:::

::: example ex:und-two-step-minus (Giải 2x - 7 = 15)
Các bước đi tới là “nhân 2”, rồi “trừ 7”. Làm ngược “trừ 7” trước.

$$
\begin{aligned} 2x - 7 &= 15 && \text{phương trình đã cho} \\ 2x &= 22 && \text{cộng 7 vào cả hai vế} \\ x &= 11 && \text{chia cả hai vế cho 2} \end{aligned}
$$

Thử lại: $2 \cdot 11 - 7 = 22 - 7 = 15$.
:::

::: example ex:und-two-step-divide (Giải x/4 + 3 = 8)
Các bước đi tới là “chia cho 4”, rồi “cộng 3”. Làm ngược “cộng 3” trước.

$$
\begin{aligned} \frac{x}{4} + 3 &= 8 && \text{phương trình đã cho} \\ \frac{x}{4} &= 5 && \text{trừ 3 ở cả hai vế} \\ x &= 20 && \text{nhân cả hai vế với 4} \end{aligned}
$$

Thử lại: $20 \div 4 + 3 = 5 + 3 = 8$.
:::

## Dấu ngoặc làm thay đổi thứ tự

Dấu ngoặc cho bạn biết bước nào làm trước. Trong $\frac{x + 3}{2} = 9$, gạch phân số đóng vai trò như một dấu ngoặc bao quanh $x + 3$. Vậy các bước đi tới là “cộng 3” trước, rồi “chia cho 2”. Lúc này phép chia là bước cuối cùng, và bạn làm ngược nó trước.

::: example ex:und-brackets (Giải (x + 3)/2 = 9)
$$
\begin{aligned} \frac{x + 3}{2} &= 9 && \text{phương trình đã cho} \\ x + 3 &= 18 && \text{nhân cả hai vế với 2} \\ x &= 15 && \text{trừ 3 ở cả hai vế} \end{aligned}
$$

Thử lại: $(15 + 3) \div 2 = 18 \div 2 = 9$.
:::

::: example ex:und-not-two-step (Không phải ví dụ: x ở cả hai vế)
Phương trình $3x + 5 = x + 9$ có ẩn ở cả hai vế. Không có một hàng máy nào đưa $x$ đến một số đã biết, nên bạn không thể làm ngược từng bước bắt đầu từ một số. Chương 7 chỉ cách giải phương trình này.
:::

::: pitfall pit:und-order (Làm ngược sai thứ tự)
Để giải $3x + 5 = 20$, có người học chia cho 3 trước: $20 \div 3 = \frac{20}{3}$, rồi $\frac{20}{3} - 5 = \frac{5}{3}$. Cách này làm ngược bước đầu tiên trước bước cuối cùng. @fig:und-order so sánh hai thứ tự. Chỉ thứ tự đúng mới qua được phép thử lại.
:::

::: figure fig:und-order {fig=s11-und-order width=0.75}
(a) Trừ 5 trước, rồi chia cho 3: đáp số 5 cho ra 20 khi thử lại. (b) Chia cho 3 trước, rồi trừ 5: đáp số $\frac{5}{3}$ cho ra 10 khi thử lại, không phải 20.
:::

::: check chk:und-two-step
1. Giải $4x + 1 = 29$.
2. Giải $5x - 12 = 23$.
3. Giải $\frac{x}{3} - 2 = 4$.
4. Trong $\frac{x - 6}{5} = 2$, bạn làm ngược bước nào trước? Hãy giải phương trình đó.
:::
