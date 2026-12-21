---
title: "Các nhóm của cuốn sách này"
source: content/A8-representations-of-finite-groups/00-front/03-a8-groups.md
source_hash: "1a43520e"
translator: agent
reviewed_by: ""
---

Mười một nhóm nhỏ xuất hiện xuyên suốt cuốn sách này. Mỗi chương gặp chúng trước khi phát biểu một định lý, và mỗi định lý được kiểm tra trên các bảng của chúng. Trang này cho mỗi nhóm với cấp, các phần tử sinh và các hệ thức, hình hay tập mà nó tác động lên, và các lớp liên hợp của nó. Năm trong số các nhóm là nhóm các phép đối xứng của các hình trong @fig:a8-shapes. Một lớp liên hợp được cho bởi cấp của các phần tử của nó và cỡ của nó. Chẳng hạn, "cấp 2: 3" là một lớp gồm 3 phần tử cấp 2. Gói Go `examples/A8/groups` xây dựng mỗi nhóm từ hai hoặc ba phần tử sinh, như một nhóm các hoán vị, và kiểm tra cấp và các lớp của trang này.

::: figure fig:a8-shapes {fig=a8-front-shapes width=0.95}
Năm hình và các nhóm gồm các phép đối xứng của chúng. Tam giác và hình vuông, với mọi phép đối xứng của chúng, cho $S_3$ và $D_4$. Các phép quay của tứ diện, hình lập phương và khối hai mươi mặt cho $A_4$, $S_4$ và $A_5$. Các cạnh ở phía sau của ba khối được vẽ nét đứt.
:::

## Các nhóm cyclic $C_n$

$C_n = \langle r \mid r^n = 1 \rangle$ có cấp $n$. Nó là nhóm các phép quay của một đa giác đều $n$ cạnh, và là nhóm các căn bậc $n$ của đơn vị với phép nhân. Nó là nhóm abel, nên mỗi phần tử tự nó là một lớp. Chẳng hạn, $C_6$ có 6 lớp cỡ 1: một lớp cấp 1, một lớp cấp 2, hai lớp cấp 3 và hai lớp cấp 6. Các nhóm cyclic là những ví dụ đầu tiên của các Chương 1, 2 và 4, và Chương 5 cảm sinh từ chúng.

## Nhóm đối xứng $S_3$

$S_3 = \langle r, s \mid r^3 = s^2 = 1,\ srs^{-1} = r^{-1} \rangle$ có cấp 6. Nó là nhóm mọi phép đối xứng của một tam giác đều, và là nhóm mọi hoán vị của ba đỉnh của tam giác. Phép quay $r$ một góc $2\pi/3$ là 3-chu trình $(1\ 2\ 3)$, và phép phản xạ $s$ là một phép chuyển vị. Các lớp là cấp 1: 1, cấp 2: 3 (các phép phản xạ) và cấp 3: 2 (hai phép quay). $S_3$ mở đầu các Chương 1 và 3, và Chương 11 nghiên cứu nó trên $\mathbb{F}_2$ và $\mathbb{F}_3$.

## Nhóm nhị diện $D_4$ và nhóm quaternion $Q_8$

$D_4 = \langle r, s \mid r^4 = s^2 = 1,\ srs^{-1} = r^{-1} \rangle$ có cấp 8. Nó là nhóm mọi phép đối xứng của một hình vuông, với $r$ là phép quay một góc $\pi/2$. Các lớp là cấp 1: 1, cấp 2: 1 (phép quay $r^2$ một góc $\pi$) và cấp 4: 2 (các phép quay một góc $\pm\pi/2$). Hai lớp còn lại là cấp 2: 2 (các phép phản xạ qua các đường chéo) và cấp 2: 2 (các phép phản xạ qua các đường thẳng đi qua trung điểm của hai cạnh đối nhau).

$Q_8 = \langle i, j \mid i^4 = 1,\ i^2 = j^2,\ jij^{-1} = i^{-1} \rangle$ có cấp 8. Các phần tử của nó là $\pm 1$, $\pm i$, $\pm j$ và $\pm k$, với $k = ij$, và chúng nhân với nhau như các quaternion. Chương 1 viết chúng thành các ma trận phức cỡ $2 \times 2$. Các lớp là cấp 1: 1, cấp 2: 1 (phần tử $-1$) và ba lớp cấp 4, mỗi lớp 2 phần tử: $\{\pm i\}$, $\{\pm j\}$ và $\{\pm k\}$. $D_4$ và $Q_8$ không đẳng cấu, vì $D_4$ có 5 phần tử cấp 2 còn $Q_8$ có một. Chương 4 chứng minh rằng chúng có cùng bảng đặc trưng, và Chương 10 phân biệt chúng bằng chỉ số Frobenius-Schur.

## Nhóm thay phiên $A_4$

$A_4 = \langle a, b \mid a^2 = b^3 = (ab)^3 = 1 \rangle$ có cấp 12. Nó là nhóm các hoán vị chẵn của bốn điểm, và là nhóm các phép quay của một tứ diện đều, các phép này hoán vị bốn đỉnh của tứ diện. Các lớp là cấp 1: 1, cấp 2: 3, cấp 3: 4 và cấp 3: 4. 3 phần tử cấp 2 là các phép quay một góc $\pi$ quanh các trục đi qua trung điểm của hai cạnh đối nhau. 8 phần tử cấp 3 là các phép quay một góc $2\pi/3$ và $4\pi/3$ quanh các trục đi qua một đỉnh và tâm của mặt đối diện. Chúng tạo thành hai lớp, mỗi lớp 4 phần tử: nhìn từ đỉnh của nó, mỗi phép quay quay theo chiều này hoặc theo chiều kia. $A_4$ có 4 lớp và 3 đặc trưng bậc 1, nên Chương 4 tìm ra bảng của nó nhanh chóng, và Chương 5 tìm lại bảng đó bằng cảm sinh.

## Nhóm đối xứng $S_4$

$S_4 = \langle a, b \mid a^2 = b^3 = (ab)^4 = 1 \rangle$ có cấp 24. Nó là nhóm mọi hoán vị của bốn điểm, và là nhóm mọi phép đối xứng của một tứ diện đều. Nó cũng là nhóm các phép quay của một hình lập phương, các phép này hoán vị bốn đường chéo dài của hình lập phương. Các lớp được cho bởi các kiểu chu trình, và trong hình lập phương chúng là các phép quay sau:

- cấp 1: 1, phần tử đơn vị;
- cấp 2: 3, các tích của hai phép chuyển vị rời nhau, các phép quay một góc $\pi$ quanh các trục đi qua tâm của hai mặt đối diện;
- cấp 2: 6, các phép chuyển vị, các phép quay một góc $\pi$ quanh các trục đi qua trung điểm của hai cạnh đối nhau;
- cấp 3: 8, các 3-chu trình, các phép quay một góc $\pm 2\pi/3$ quanh các đường chéo dài;
- cấp 4: 6, các 4-chu trình, các phép quay một góc $\pm\pi/2$ quanh các trục đi qua tâm của hai mặt đối diện.

$S_4$ có mặt trong mọi chương của cuốn sách. Chương 4 mở đầu bằng bảng của nó, và Chương 11 nghiên cứu nó trên $\mathbb{F}_2$ và $\mathbb{F}_3$.

## Nhóm thay phiên $A_5$

$A_5 = \langle a, b \mid a^2 = b^3 = (ab)^5 = 1 \rangle$ có cấp 60. Nó là nhóm các hoán vị chẵn của năm điểm, và là nhóm các phép quay của một khối hai mươi mặt đều. Các lớp là các phép quay sau của khối hai mươi mặt:

- cấp 1: 1, phần tử đơn vị;
- cấp 2: 15, các phép quay một góc $\pi$ quanh 15 trục đi qua trung điểm của hai cạnh đối nhau;
- cấp 3: 20, các phép quay một góc $\pm 2\pi/3$ quanh 10 trục đi qua tâm của hai mặt đối diện;
- cấp 5: 12, các phép quay một góc $\pm 2\pi/5$ quanh 6 trục đi qua hai đỉnh đối diện;
- cấp 5: 12, các phép quay một góc $\pm 4\pi/5$ quanh cùng các trục đó.

$A_5$ là nhóm đơn, theo A3, Chương 6. Chương 4 xây dựng bảng của nó, Chương 7 dùng bảng đó để kiểm tra các bổ đề của định lý Burnside, và Chương 10 quyết định những biểu diễn nào của nó là thực.

## Nhóm đối xứng $S_5$

$S_5$ là nhóm mọi hoán vị của năm điểm, có cấp 120. Nó được sinh bởi phép chuyển vị $(1\ 2)$ và 5-chu trình $(1\ 2\ 3\ 4\ 5)$. Các lớp của nó là các kiểu chu trình của nó. Đó là cấp 1: 1, cấp 2: 10 (các phép chuyển vị), cấp 2: 15 (hai phép chuyển vị rời nhau), cấp 3: 20 (các 3-chu trình) và cấp 4: 30 (các 4-chu trình). Hai lớp cuối là cấp 5: 24 (các 5-chu trình) và cấp 6: 20 (một 3-chu trình nhân với một phép chuyển vị rời nó). Chương 4 xây dựng bảng của nó, và các Chương 8 và 9 xây dựng lại bảng đó từ các phân hoạch và các bảng Young.

## Nhóm Frobenius $F_{20}$

$F_{20}$ là nhóm các ánh xạ $x \mapsto ax + b$ của trường $\mathbb{F}_5$, với $a \neq 0$, với phép hợp thành. Nó có cấp 20. Nó được sinh bởi $t : x \mapsto x + 1$ và $m : x \mapsto 2x$, với $t^5 = m^4 = 1$ và $mtm^{-1} = t^2$, nên nó là tích nửa trực tiếp $C_5 \rtimes C_4$ của Câu 8 trong @sec:a8-are-you-ready. Nó tác động trên năm điểm của $\mathbb{F}_5$. Các lớp là cấp 1: 1, cấp 2: 5 (các ánh xạ $x \mapsto -x + b$), cấp 4: 5 (các ánh xạ $x \mapsto 2x + b$), cấp 4: 5 (các ánh xạ $x \mapsto 3x + b$) và cấp 5: 4 (các phép tịnh tiến $x \mapsto x + b$ với $b \neq 0$). Chương 5 xây dựng bảng của nó bằng cảm sinh từ $C_5$, Chương 6 bằng phương pháp nhóm nhỏ, và Chương 7 dùng nó làm ví dụ về một nhóm Frobenius.

## Các nhóm $\mathrm{SL}_2(\mathbb{F}_3)$ và $\mathrm{GL}_2(\mathbb{F}_3)$

$\mathrm{GL}_2(\mathbb{F}_3)$ là nhóm các ma trận khả nghịch cỡ $2 \times 2$ trên trường $\mathbb{F}_3$, có cấp $(9 - 1)(9 - 3) = 48$. Nó tác động trên 8 vectơ khác không của $\mathbb{F}_3^2$, và trên 4 đường thẳng qua gốc tọa độ. Tác động trên các đường thẳng có hạt nhân $\{\pm I\}$ và cho một đẳng cấu từ $\mathrm{GL}_2(\mathbb{F}_3)/\{\pm I\}$ lên $S_4$. Nhóm này được sinh bởi các ma trận
$$\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}, \quad \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}, \quad \begin{pmatrix} 2 & 0 \\ 0 & 1 \end{pmatrix}.$$
Nó có 8 lớp: cấp 1: 1, cấp 2: 1 (ma trận $-I$), cấp 2: 12, cấp 3: 8, cấp 4: 6, cấp 6: 8, cấp 8: 6 và cấp 8: 6. A4, Mục 10.8 đã đếm các lớp này, và Chương 6 tìm bậc của các đặc trưng của $\mathrm{GL}_2$ trên mọi trường hữu hạn.

$\mathrm{SL}_2(\mathbb{F}_3)$ là nhóm con gồm các ma trận có định thức 1, có cấp 24. Nó được sinh bởi ma trận thứ nhất ở trên và chuyển vị của ma trận đó. Nó có 7 lớp: cấp 1: 1, cấp 2: 1, cấp 3: 4, cấp 3: 4, cấp 4: 6, cấp 6: 4 và cấp 6: 4. 6 phần tử cấp 4 của nó, cùng với $\pm I$, tạo thành một nhóm con chuẩn tắc đẳng cấu với $Q_8$, sinh bởi
$$\begin{pmatrix} 0 & 2 \\ 1 & 0 \end{pmatrix} \quad \text{and} \quad \begin{pmatrix} 1 & 1 \\ 1 & 2 \end{pmatrix}.$$
Thương của $\mathrm{SL}_2(\mathbb{F}_3)$ theo $\{\pm I\}$ đẳng cấu với $A_4$, trong khi $S_4$ chứa $A_4$ như một nhóm con. Hai nhóm có cùng cấp, nhưng $\mathrm{SL}_2(\mathbb{F}_3)$ có 7 lớp liên hợp còn $S_4$ có 5, nên các nhóm và các bảng của chúng khác nhau. Chương 4 tính cả hai bảng bằng chương trình của Mục 4.7.
