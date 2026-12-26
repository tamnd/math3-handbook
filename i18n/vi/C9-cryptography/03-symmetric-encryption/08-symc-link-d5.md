---
title: "MixColumns như một mã"
source: content/C9-cryptography/03-symmetric-encryption/08-symc-link-d5.md
source_hash: "75f7c85c"
translator: agent
reviewed_by: ""
---

## Một mã độ dài 8 {#sec:symc-link-code link=D5}

Mục này nối MixColumns với các mã của D5. Phần còn lại của sách không phụ thuộc vào mục này. Những người thiết kế AES đã lấy ma trận của họ từ lý thuyết mã, và một định lý của D5 nói rằng không ma trận nào làm tốt hơn.

Hãy viết bốn byte của một cột $u$ và bốn byte của ảnh $Mu$ của nó cạnh nhau. Tập
$$ C = \{ (u, Mu) : u \in \mathbb{F}_{256}^4 \} $$ {#eq:symc-code}
là một không gian con của $\mathbb{F}_{256}^8$ có số chiều 4. Vậy tập này là một [[linear-code|mã tuyến tính]] (@def:lcod-linear-code) với ma trận sinh $G = [\, I_4 \mid M^{\mathsf T} \,]$. Bảng chữ cái của mã có 256 ký hiệu, mỗi ký hiệu ứng với một byte. [[hamming-weight|Trọng số]] của từ $(u, Mu)$ là $\operatorname{wt}(u) + \operatorname{wt}(Mu)$. Theo @thm:lcod-min-weight, trọng số nhỏ nhất của một từ khác 0 là [[minimum-distance|khoảng cách tối thiểu]] của mã. Nhưng trọng số này cũng là số nhánh của $M$ như ta đã định nghĩa ở @sec:symc-aes. Vậy ta có một bảng đối chiếu.

| Trong AES | Trong lý thuyết mã |
| --- | --- |
| một cột và ảnh của nó | một từ mã độ dài 8 |
| số byte khác 0 trong cả hai | trọng số của từ mã |
| số nhánh của $M$ | khoảng cách tối thiểu $d$ của $C$ |
| mọi ma trận con vuông của $M$ đều khả nghịch | mọi 4 cột của $G$ đều độc lập |
| số nhánh lớn nhất có thể | một mã MDS |

::: proposition prop:symc-branch-code (Số nhánh không vượt quá 5)
Cho $A$ là một ma trận khả nghịch cỡ $r$ trên một trường hữu hạn. Số nhánh của $A$ là khoảng cách tối thiểu của mã $\{(u, Au)\}$ có độ dài $2r$ và số chiều $r$. Số nhánh này không vượt quá $r + 1$, và đẳng thức xảy ra khi và chỉ khi mã là một mã MDS. Với $r = 4$, cận này bằng 5, và $M$ đạt được cận đó.
:::

::: proof
Khẳng định thứ nhất đã được chứng minh ở trên cho $M$, và chứng minh cho $A$ cũng như vậy. [[singleton-bound|Cận Singleton]] (@thm:cbd-singleton) cho $k + d \le n + 1$. Ở đây $k = r$ và $n = 2r$, nên $d \le r + 1$. Đẳng thức chính là định nghĩa của một [[mds-code|mã MDS]] (@def:cbd-mds). Theo @prop:symc-mixcolumns, số nhánh của $M$ bằng 5.
:::

Dòng thứ tư của bảng là tiêu chuẩn của @prop:cbd-mds-columns. Hãy chọn $4 - j$ cột của phần $I_4$ và $j$ cột của phần $M^{\mathsf T}$. Định thức của ma trận tạo bởi các cột này, sai khác một dấu, là một định thức con cỡ $j$ của $M$. Vậy 69 định thức con của @exr:symc-mixcolumns ứng với 70 cách chọn 4 cột trong 8 cột, trừ đi cách chọn chính $I_4$.

::: example ex:symc-min-words (Các từ có trọng số 5)
Có bao nhiêu cột $u$ đạt giá trị 5? Hãy chọn 5 trong 8 vị trí. Các từ của $C$ bằng 0 ở ba vị trí còn lại tạo thành một không gian có số chiều $4 - 3 = 1$, vì mọi 3 cột của $G$ đều độc lập. Vậy có 255 từ như vậy khác 0. Các từ này có trọng số không vượt quá 5, và vì $d = 5$, trọng số đúng bằng 5. Tổng cộng có $\binom{8}{5} \cdot 255 = 14280$ từ có trọng số 5, trong số $2^{32} - 1$ từ khác 0.
:::

Hãy so sánh với hệ mã nhỏ của @sec:symc-differential. Hệ mã đó chỉ di chuyển các bit, và một ánh xạ $A$ như vậy có $\operatorname{wt}(Au) = \operatorname{wt}(u)$. Vậy một bit đơn lẻ đi đến một bit đơn lẻ, và số nhánh, tính theo bit, bằng 2. Đó là lý do vết tốt nhất của hệ mã nhỏ chỉ có bốn hộp S hoạt động trong ba vòng.

Mã này còn cho ta một kết quả thứ hai. Một mã MDS với $d = 5$ sửa được 4 ký hiệu bị xóa (@prop:chan-erasures). Trong AES, điều này có nghĩa là bốn byte bất kỳ trong tám byte của một cột và ảnh của nó xác định bốn byte còn lại. Một kẻ tấn công biết hai byte trước MixColumns và hai byte sau MixColumns sẽ biết toàn bộ cột.

Vì sao những người thiết kế không lấy một ma trận lớn hơn? Tám byte một lúc sẽ cho số nhánh 9. Nhưng ma trận đó có 64 phần tử, và mỗi phép nhân tốn thời gian. Các phần tử $\texttt{01}$, $\texttt{02}$ và $\texttt{03}$ của $M$ có chi phí thấp, vì một tích với chúng cần nhiều nhất là một phép dịch và hai phép cộng. Và 25 hộp S hoạt động trong bốn vòng là đủ.

::: check chk:symc-link-d5
1. Số nhánh của ma trận đơn vị cỡ 4 là bao nhiêu?
2. Từ nào của $C$ ứng với $u = (\texttt{01}, 0, 0, 0)$, và trọng số của từ đó là bao nhiêu?
3. Một ma trận cỡ 4 trên $\mathbb{F}_{256}$ có một phần tử bằng 0. Số nhánh của ma trận này có thể bằng 5 không?
:::
