---
title: "Thuật toán"
source: content/C5-data-analysis/09-spectral-clustering/05-spc-algorithm.md
source_hash: "c3df5600"
translator: agent
reviewed_by: ""
---

@sec:spc-cuts đã nới lỏng lát cắt chuẩn hóa thành $k$ vectơ riêng của $L_{\mathrm{sym}}$ và để ngỏ một bước làm tròn. Ng, Jordan và Weiss làm tròn bằng k-means trên các hàng của các vectơ riêng, sau khi co giãn mỗi hàng về độ dài 1 [@ngjordanweiss2002]. Mục này phát biểu phương pháp của họ, chứng minh rằng nó tìm ra các nhóm khi không có cạnh nào nối chúng, và chạy nó trên các vành và trên các chữ số viết tay.

## Các hàng như những điểm mới

::: definition def:spc-embedding (Nhúng phổ)
Cho $W$ là một đồ thị tương tự có mọi bậc đều dương, và giả sử $\lambda_k < \lambda_{k + 1}$ với $L_{\mathrm{sym}}$. Cho $U$ là một ma trận $n \times k$ có các cột trực chuẩn là các vectơ riêng của $L_{\mathrm{sym}}$ ứng với $\lambda_1, \dots, \lambda_k$, và cho $u_i^{\mathsf T}$ là hàng $i$ của $U$. **Nhúng phổ** ánh xạ đỉnh $i$ tới $t_i = u_i / \lVert u_i \rVert$, hoặc tới $t_i = 0$ khi $u_i = 0$.
:::

::: lean def:spc-embedding
:::

Ma trận $U$ không duy nhất. Các cột của nó sinh ra tổng của các không gian riêng ứng với $\lambda_1, \dots, \lambda_k$, và tổng này duy nhất vì $\lambda_k < \lambda_{k + 1}$. Mỗi lựa chọn khác có dạng $U Q$ với $Q$ trực giao, và nó ánh xạ đỉnh $i$ tới $Q^{\mathsf T} t_i$. Một ánh xạ trực giao giữ nguyên mọi khoảng cách, nên k-means cho cùng các cụm với cả hai. Phương pháp không phụ thuộc vào các vectơ riêng mà một bộ giải tình cờ trả về.

**Phân cụm phổ** phân cụm các đỉnh của một đồ thị tương tự bằng k-means trên một nhúng phổ. @alg:spc-njw phát biểu nó theo dạng của Ng, Jordan và Weiss.

::: algorithm alg:spc-njw (Phân cụm phổ của Ng, Jordan và Weiss)
1. xây dựng một đồ thị tương tự $W$ trên dữ liệu (@alg:spc-graph)
2. $U \leftarrow$ các vectơ riêng trực chuẩn của $L_{\mathrm{sym}}$ ứng với $k$ trị riêng nhỏ nhất của nó, làm các cột của một ma trận $n \times k$
3. với $i = 1, \dots, n$: $t_i \leftarrow u_i / \lVert u_i \rVert$
4. phân cụm $t_1, \dots, t_n$ bằng k-means với khởi tạo k-means++ và nhiều lần chạy (@alg:kmc-plusplus, @alg:kmc-lloyd)
5. trả về các nhãn của các điểm
:::

Hàm `NJW` của gói `spectral` thực hiện các dòng 2 đến 5. Nó nhận các vectơ riêng từ hàm gọi, hoặc từ một bộ giải cho ma trận đầy khi đồ thị nhỏ.

```go file=examples/C5/spectral/njw.go region=spc-njw
if U == nil {
    _, U = Smallest(SymLaplacian(g)) // eigenvectors of L_sym, smallest eigenvalue first
}
T := Embed(U, k)                                 // the first k entries of each row, scaled to length 1
lab, _, _ := cluster.KMeans(r, T, k, runs, true) // k-means++ seeding, best of the runs
```

Các phiên bản khác làm tròn các vectơ riêng khác. Shi và Malik dùng các vectơ riêng của $L_{\mathrm{rw}}$, có các hàng là $D^{-1/2} u_i$, không co giãn về độ dài 1 [@shimalik2000]. Phiên bản không chuẩn hóa lấy các vectơ riêng của $L$ và nới lỏng lát cắt tỉ lệ. Von Luxburg ưa các phiên bản chuẩn hóa hơn, vì chỉ chúng cân bằng lát cắt theo thể tích và phép nới lỏng của chúng hội tụ khi mẫu lớn lên [@vonluxburg2007].

## Trường hợp lý tưởng

::: theorem thm:spc-ideal (Phân cụm phổ trong trường hợp lý tưởng)
Cho đồ thị tương tự có các thành phần liên thông $A_1, \dots, A_k$ và mọi bậc đều dương. Cho $U$ là một ma trận $n \times k$ có các cột trực chuẩn sinh ra không gian null của $L_{\mathrm{sym}}$, và cho $Z$ có các cột $z_j = D^{1/2} \mathbf{1}_{A_j} / \sqrt{\operatorname{vol} A_j}$.

1. $U = Z Q$ với một ma trận trực giao $Q$ cỡ $k \times k$.
2. Cho $q_j^{\mathsf T}$ là hàng $j$ của $Q$. Với $i \in A_j$, $u_i = \sqrt{d_i / \operatorname{vol} A_j} \, q_j$ và $t_i = q_j$. Vậy phép nhúng ánh xạ mỗi thành phần tới một điểm, và $k$ điểm đó trực chuẩn.
3. Mỗi lần chạy k-means với khởi tạo k-means++ trên $t_1, \dots, t_n$ trả về các thành phần làm các cụm của nó.
:::

::: proof
Theo phần 4 của @thm:spc-laplacians, không gian null của $L_{\mathrm{sym}}$ có số chiều $k$ và được sinh bởi các $D^{1/2} \mathbf{1}_{A_j}$. Các vectơ này có giá rời nhau và $\lVert D^{1/2} \mathbf{1}_{A_j} \rVert^2 = \sum_{i \in A_j} d_i = \operatorname{vol} A_j$, nên các $z_j$ lập thành một cơ sở trực chuẩn của không gian null. Các cột của $U$ lập thành một cơ sở khác. Vậy $U = Z Q$ với $Q = Z^{\mathsf T} U$, và $Q^{\mathsf T} Q = U^{\mathsf T} Z Z^{\mathsf T} U = U^{\mathsf T} U = I_k$, vì $Z Z^{\mathsf T}$ là phép chiếu trực giao lên không gian cột của $U$. Điều này chứng minh phần 1.

Hàng $i$ của $Z$ có phần tử khác không duy nhất là $\sqrt{d_i / \operatorname{vol} A_j}$, ở cột $j$, với $i \in A_j$. Vậy hàng $i$ của $U = Z Q$ là số này nhân với hàng $j$ của $Q$. Các hàng của một ma trận trực giao là trực chuẩn, nên $\lVert u_i \rVert = \sqrt{d_i / \operatorname{vol} A_j} > 0$ và $t_i = q_j$. Điều này chứng minh phần 2.

Với phần 3, dữ liệu đã nhúng gồm $k$ điểm phân biệt $q_1, \dots, q_k$, cách nhau $\sqrt 2$. k-means++ chọn tâm đầu tiên trong dữ liệu. Mỗi tâm sau được chọn với xác suất tỉ lệ với bình phương khoảng cách tới tâm gần nhất đã có (@alg:kmc-plusplus). Một điểm trùng với một tâm có xác suất 0, nên mỗi lần chọn là một $q_j$ mới, và $k$ tâm là $q_1, \dots, q_k$. Bước gán đầu tiên đặt mỗi $t_i = q_j$ vào tâm ở khoảng cách 0, nên các cụm là các thành phần. Các trung bình chính là các tâm đó, và bước tiếp theo không đổi nhãn nào. Hàm mục tiêu bằng 0, giá trị nhỏ nhất của nó, nên lần tốt nhất trong nhiều lần chạy lại cho các thành phần.
:::

::: lean thm:spc-ideal
:::

Việc co giãn về độ dài 1 là quan trọng. Nếu không có nó, các hàng của một thành phần nằm trên tia đi qua $q_j$, ở các khoảng cách $\sqrt{d_i / \operatorname{vol} A_j}$ tới gốc tọa độ. Khi đó một đỉnh có bậc nhỏ nằm gần gốc tọa độ, gần các tia của mọi thành phần. Khi có vài cạnh nối các thành phần, một đỉnh như vậy dễ bị xếp sai.

@fig:spc-rings trở lại các vành của Chương 7. Với $k = 2$, k-means (20 lần chạy, hạt giống 2) cắt mặt phẳng thành hai nửa, với chỉ số Rand hiệu chỉnh $-0.0012$ (@def:kmc-ari). Đồ thị 10 láng giềng gần nhất của @sec:spc-graphs có các vành là các thành phần của nó, và @thm:spc-ideal áp dụng được: phân cụm phổ tìm ra các vành.

::: figure fig:spc-rings {fig=c5-spc-rings width=0.95}
Hai vành mô phỏng của Chương 7, mỗi vành 150 điểm trên các bán kính 1 và 3 (hạt giống 20261223). Trái: k-means với $k = 2$ chia mặt phẳng thành hai nửa, với chỉ số Rand hiệu chỉnh $-0.0012$ và 143 điểm bị xếp sai. Phải: @alg:spc-njw trên đồ thị 10 láng giềng gần nhất tìm ra hai vành, với chỉ số Rand hiệu chỉnh 1.
:::

Đồ thị Gauss của các vành là liên thông, nên đây không phải trường hợp lý tưởng. Với $\sigma = 0.5$ các trị riêng của nó là $0$, $0.0013$ rồi đến $0.0131$, và phép nhúng gần với phép nhúng lý tưởng (@fig:spc-embedding). @sec:spc-perturbation giải thích vì sao.

::: figure fig:spc-embedding {fig=c5-spc-embedding width=0.95}
Các hàng của $U$ (trái) và các điểm đã nhúng $t_i$ (phải) với đồ thị Gauss có $\sigma = 0.5$ trên hai vành, tô theo màu của vành. Các hàng của mỗi vành nằm gần một tia, ở các khoảng cách thay đổi theo bậc. Sau khi co giãn, 150 điểm của mỗi vành nằm trong một cung $0.61$ độ, và hai cung cách nhau ít nhất $89.17$ độ. Phân cụm phổ tìm ra các vành, với chỉ số Rand hiệu chỉnh 1.
:::

Các hình trăng khuyết của @sec:spc-graphs cho thấy vai trò của đồ thị. Lấy 100 điểm mô phỏng trên mỗi hình trăng khuyết, với cùng độ nhiễu 0.08 (hạt giống 20261901). k-means với $k = 2$ có chỉ số Rand hiệu chỉnh 0.2564 và xếp sai 49 điểm. Phân cụm phổ trên đồ thị Gauss với $\sigma = 0.1$ tìm ra các hình trăng khuyết, với chỉ số 1. Với $\sigma = 0.15$ nó xếp sai 3 điểm, và trên đồ thị 5 láng giềng gần nhất nó xếp sai 21 điểm, với chỉ số 0.6223. Đồ thị quyết định phương pháp có thể nhìn thấy gì.

## Tính các vectơ riêng

Các bộ giải trị riêng cho ma trận đầy của C3 tốn $O(n^3)$ phép toán. Các đồ thị của phân cụm phổ là thưa, và ta chỉ cần vài vectơ riêng. Phương pháp Lanczos (@alg:arn-lanczos) chỉ cần tích $v \mapsto L_{\mathrm{sym}} v = v - D^{-1/2} W D^{-1/2} v$. Với một đồ thị $k$ láng giềng gần nhất, tích này tốn $O(nk)$ phép toán. Các trị riêng nhỏ nhất của $L_{\mathrm{sym}}$ nằm ở đầu mút phổ của nó, nên các giá trị Ritz hội tụ tới chúng trước (@thm:arn-kaniel-paige).

Trong số học dấu phẩy động, các vectơ Lanczos mất tính trực giao khi các giá trị Ritz hội tụ, và các bản sao của những trị riêng đã hội tụ xuất hiện (@thm:arn-paige). Hàm `Lanczos` của gói `spectral` trực giao hóa mỗi vectơ mới với mọi vectơ trước đó, hai lần. Việc này tốn $O(nm^2)$ phép toán cho $m$ bước, là nhỏ khi $m$ cỡ vài trăm. Phần dư $\lVert L_{\mathrm{sym}} y - \theta y \rVert$ của mỗi cặp Ritz được tính từ ma trận ba đường chéo (@eq:arn-residual).

Trên câu lạc bộ karate, từ một vectơ khởi đầu ngẫu nhiên có phân phối chuẩn, với hạt giống 1, sai số của $\lambda_2(L_{\mathrm{sym}})$ là $1.1 \cdot 10^{-8}$ sau 15 bước và $1.8 \cdot 10^{-12}$ sau 18 bước. Sau 25 bước không gian Krylov là bất biến và phương pháp dừng. Lý do là $L_{\mathrm{sym}}$ của câu lạc bộ có 25 trị riêng phân biệt, một trong số đó là trị riêng 1 với bội 10.

## Các chữ số viết tay

Đồ thị chữ số viết tay của @sec:spc-graphs có 1797 đỉnh. Hai trăm bước Lanczos cho mười trị riêng nhỏ nhất của $L_{\mathrm{sym}}$ với phần dư dưới $10^{-12}$. Chúng là 0, $0.0028$, $0.0061$, $0.0080$, $0.0092$, $0.0121$, $0.0127$, $0.0184$, $0.0208$ và $0.0337$, và trị riêng thứ mười một là $0.0373$ (@fig:spc-digits, trái). Bước nhảy sau trị riêng thứ mười là $0.0035$, nhỏ hơn bước nhảy $0.0130$ trước nó. Vậy quy tắc khe trị riêng không gợi ý 10 nhóm, và ta lấy $k = 10$ từ mười chữ số.

::: figure fig:spc-digits {fig=c5-spc-digits width=0.95}
Trái: mười hai trị riêng nhỏ nhất của $L_{\mathrm{sym}}$ với đồ thị 10 láng giềng gần nhất của 1797 chữ số viết tay [@alpaydin1998], không có bước nhảy rõ ràng sau trị riêng thứ mười. Bước nhảy lớn nhất trong số đó là sau trị riêng thứ mười một, lên $0.0548$. Phải: số lượng của mỗi chữ số (cột) trong mỗi cụm của mười cụm của @alg:spc-njw (hàng). Chỉ số Rand hiệu chỉnh là 0.8192 và 202 ảnh bị xếp sai. Các chữ số một rơi vào ba cụm, lần lượt 98, 57 và 27 chữ số, chung với các chữ số tám, chín và ba.
:::

Phân cụm phổ với 20 lần chạy k-means (hạt giống 1) xếp sai 202 trong 1797 ảnh, với chỉ số Rand hiệu chỉnh 0.8192. k-means thông thường trên các mức xám thô, với cùng hạt giống và số lần chạy, xếp sai 367 ảnh với chỉ số 0.6717. Bảy cụm gần như chỉ gồm một chữ số. Các chữ số một là khó nhất: ảnh của chúng khác nhau về độ nghiêng và độ dày nét, và đồ thị nối nhiều ảnh trong số đó với các chữ số tám, chín và ba.

::: check chk:spc-algorithm
1. Vì sao một cơ sở trực chuẩn khác của cùng các không gian riêng lại cho cùng các cụm?
2. Trong @thm:spc-ideal, các hàng của $U$ trước khi co giãn là gì, và vì sao một đỉnh có bậc nhỏ nằm gần gốc tọa độ?
3. Vì sao phương pháp Lanczos hợp với một đồ thị $k$ láng giềng gần nhất hơn một bộ giải cho ma trận đầy?
:::
