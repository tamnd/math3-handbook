---
title: "Một lần chụp ngắn hơn"
source: content/C6-signal-processing/10-compressed-sensing/01-cpsr-opening.md
source_hash: "ca0b8831"
translator: agent
reviewed_by: ""
---

Bức ảnh trong @fig:cpsr-scan có $16\,384$ giá trị, và máy chụp đã đo $2049$ con số. Nếu chỉ đếm số phương trình thì phần còn lại của bức ảnh là tùy ý. Nhưng bức ảnh có ít cạnh, nên gần như mọi hiệu của nó bằng $0$. Phương pháp chỉ biết điều này, và không biết các cạnh nằm ở đâu. Ở đây, chừng ấy đủ để thay cho bảy phần tám dữ liệu.

## Bài toán tuyến tính

Ta nghiên cứu câu hỏi này cho các vectơ. Một vectơ chưa biết $x \in \mathbb{K}^N$ là $k$-thưa, và ta được lấy $m$ phép đo tuyến tính, với $m$ nhỏ hơn $N$. Đó là các thành phần của $y = Ax$, trong đó **ma trận đo** $A$ có $m$ hàng. Ta được chọn $A$, nhưng phải chọn trước khi biết bất cứ điều gì về $x$. **Lấy mẫu nén** là bài toán khôi phục $x$ từ $y$, cho mọi vectơ thưa $x$ với cùng một ma trận.

Hệ $Ax = y$ có vô số nghiệm, vì không gian null của $A$ có số chiều ít nhất là $N - m$. Nghiệm có chuẩn Euclid nhỏ nhất thì dễ tính. Khi các hàng độc lập tuyến tính, nó là $w = A^* (AA^*)^{-1} y$. Nhưng nó trải tín hiệu ra mọi thành phần, như @fig:cpsr-vector sẽ cho thấy. Theo đuổi cơ sở thì lấy nghiệm có chuẩn 1 nhỏ nhất (@def:sprs-basis-pursuit, bây giờ cho ma trận $A$ bất kỳ).

::: example ex:cpsr-one-entry (Một thành phần khác không)
Cho $A$ có các hàng $(1, 1, \dots, 1)$ và $(1, 2, \dots, N)$. Nếu $x$ có một thành phần khác không $c$ ở vị trí $j$, thì $y = (c, jc)$. Vậy hai phép đo xác định $x$, với mọi $N$: số thứ nhất là giá trị, và thương $\frac{y_2}{y_1}$ là vị trí.

Theo đuổi cơ sở không phải lúc nào cũng tìm ra vectơ này. Với $x = 2e_2$ dữ liệu là $(2, 4)$, và $e_1 + e_3$ có cùng dữ liệu và cùng chuẩn 1. Vậy có hai câu hỏi khác nhau. Dữ liệu có xác định vectơ thưa hay không? Và phương pháp có tìm ra nó hay không?
:::

::: example ex:cpsr-vector (Vectơ xuyên suốt)
Tín hiệu đi suốt chương này có độ dài $N = 256$ và $8$ thành phần khác không. Vị trí của chúng là ngẫu nhiên, dấu của chúng là ngẫu nhiên, và độ lớn của chúng là các số ngẫu nhiên giữa $1$ và $2$. Ma trận $A$ có $m = 64$ hàng, và các phần tử của nó là các biến chuẩn độc lập với kỳ vọng $0$ và phương sai $\frac{1}{64}$. @fig:cpsr-vector vẽ vectơ này, dữ liệu $y = Ax$ và hai nghiệm của hệ.

Nghiệm có chuẩn Euclid nhỏ nhất có sai số tương đối $\frac{\lVert w - x \rVert}{\lVert x \rVert} = 0.906$. Thành phần lớn nhất của nó có độ lớn $0.46$, dù không thành phần khác không nào của $x$ nhỏ hơn $1.22$. Nghiệm có chuẩn 1 nhỏ nhất trùng với $x$ ở cả $256$ thành phần, với sai số không quá $10^{-12}$.
:::

::: figure fig:cpsr-vector {fig=c6-cpsr-vector width=0.95}
Vectơ xuyên suốt, $64$ phép đo của nó, nghiệm có chuẩn Euclid nhỏ nhất và nghiệm có chuẩn 1 nhỏ nhất.
:::

$64$ số liệu bằng một phần tư độ dài của $x$. Nếu có ai cho ta biết $8$ vị trí, thì $8$ phương trình là đủ để tìm $8$ giá trị. Vậy ta trả thêm $56$ phương trình vì không biết các vị trí.

Không ai chọn ma trận này một cách kỹ lưỡng. Đây là điểm chính của chương: một ma trận ngẫu nhiên là một ma trận đo tốt, và không cần điều chỉnh nó theo tín hiệu. Ta cần ba bước. Trước hết ta hỏi những ma trận nào làm cho theo đuổi cơ sở thành công (các Mục 10.2 đến 10.4). Sau đó ta cho phép có nhiễu và các vectơ chỉ gần thưa (@sec:cpsr-stable). Cuối cùng ta chứng minh rằng các ma trận ngẫu nhiên có tính chất đó khi $m$ đủ lớn, và không ma trận nào có nó khi $m$ quá nhỏ (các Mục 10.6 và 10.7).

::: check chk:cpsr-opening
1. Một ma trận $64 \times 256$ có hạng $64$. Số chiều của không gian null của nó là bao nhiêu?
2. Lấy $A$ có các hàng $e_1, \dots, e_{64}$ của ma trận đơn vị, tức là ta đo $64$ thành phần đầu tiên. Những vectơ thưa nào cho dữ liệu $0$?
3. Vì sao nghiệm có chuẩn Euclid nhỏ nhất trực giao với không gian null của $A$?
:::
