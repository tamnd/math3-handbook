---
title: Các thành phần chính qua SVD
source: content/C5-data-analysis/03-pca/02-eym-svd.md
source_hash: "80c05a90"
translator: agent
reviewed_by: ""
---

Cho $X \in \mathbb{R}^{n \times p}$ có trung bình $\bar x$ và dữ liệu đã quy tâm $X_c = X - \mathbf{1} \bar x^{\mathsf T}$ có hạng $r$. Viết SVD rút gọn là $X_c = U \Sigma V^{\mathsf T}$, với $U \in \mathbb{R}^{n \times r}$ và $V \in \mathbb{R}^{p \times r}$ có các cột trực chuẩn và $\Sigma = \operatorname{diag}(\sigma_1, \dots, \sigma_r)$, $\sigma_1 \ge \dots \ge \sigma_r > 0$. Khi đó
$$ S = \frac{1}{n - 1} X_c^{\mathsf T} X_c = V \, \frac{\Sigma^2}{n - 1} \, V^{\mathsf T} , \qquad \lambda_j = \frac{\sigma_j^2}{n - 1} , $$ {#eq:eym-s-from-svd}
và các trị riêng $\lambda_{r+1}, \dots, \lambda_p$ bằng 0. Đây là @thm:pca-svd. Ta viết $U_k$ và $V_k$ cho $k$ cột đầu tiên của $U$ và $V$, và $\Sigma_k = \operatorname{diag}(\sigma_1, \dots, \sigma_k)$.

## Điểm, vectơ tải và phép dựng lại

::: definition def:eym-scores (Vectơ tải và điểm)
Cho $X_c = U \Sigma V^{\mathsf T}$ là SVD rút gọn của dữ liệu đã quy tâm. Cột $v_j$ của $V$ là **vectơ tải** của thành phần $j$, và phần tử $v_{lj}$ của nó là hệ số tải của biến $l$ trên thành phần $j$. Điểm của hàng $i$ trên thành phần $j$ là $z_{ij} = (x_i - \bar x)^{\mathsf T} v_j$. Các điểm trên $k$ thành phần đầu tiên tạo thành ma trận $n \times k$
$$ X_c V_k = U_k \Sigma_k . $$ {#eq:eym-scores}
Bản dựng lại của hàng $i$ từ $k$ thành phần là $\hat x_i = \bar x + V_k V_k^{\mathsf T} (x_i - \bar x)$.
:::

::: lean def:eym-scores
:::

Các vectơ tải chính là các hướng chính của A1. Chữ “tải” nhấn mạnh rằng $v_{lj}$ cho biết biến $l$ nặng bao nhiêu trong thành phần $j$. Một số sách co giãn các vectơ tải theo $\sqrt{\lambda_j}$, và @sec:eym-beyond gặp cách co giãn đó trong biểu đồ kép. Mỗi $v_j$ chỉ được xác định sai khác dấu khi các $\sigma_j$ phân biệt. Một chương trình cố định dấu, chẳng hạn bằng cách làm cho phần tử có trị tuyệt đối lớn nhất là dương, rồi đổi dấu $u_j$ theo nó.

@fig:eym-mean-loadings vẽ các vectơ tải của các chữ số dưới dạng ảnh. Vectơ tải thứ nhất tối ở bên trái của phần giữa phía dưới, và sáng ở trên và dưới của các cột giữa và ở góc trên bên phải. Một ảnh có điểm thứ nhất cao có mực ở chỗ mà chữ số bốn hay chữ số sáu có nét. Các chữ số bốn có điểm thứ nhất trung bình 22.3 và các chữ số sáu 16.2, so với 5.4 của các chữ số một. Vectơ tải thứ hai là một thanh dọc tối ở hai cột giữa, sáng ở góc dưới bên phải. Một điểm thứ hai cao thuộc về các chữ số bảy (trung bình 15.8) và các chữ số một (12.7), có nét chạy dọc xuống giữa. Các vectơ tải sau cho thấy những mẫu hình mịn hơn, và chúng mang ít phương sai hơn.

::: figure fig:eym-mean-loadings {fig=c5-eym-mean-loadings width=0.95}
Chữ số trung bình $\bar x$ (trái) và sáu vectơ tải đầu tiên $v_1, \dots, v_6$ của các chữ số, mỗi cái được vẽ thành một ảnh 8 nhân 8 điểm ảnh. Ảnh trung bình đi từ trắng (0) đến đen (16), và một vectơ tải đi từ trắng ($-0.4$) qua xám (0) đến đen ($0.4$). Phương sai của sáu thành phần là 179.01, 163.72, 141.79, 101.10, 69.51 và 59.11.
:::

::: proposition prop:eym-reconstruction-error (Sai số của phép dựng lại)
Cho $1 \le k < r$, và cho $A_k$ là SVD cắt cụt hạng $k$ của $A = X_c$ (@eq:svdc-ak). Khi đó $X_c V_k V_k^{\mathsf T} = A_k$, và
$$ \sum_{i=1}^{n} \lVert x_i - \hat x_i \rVert^2 = \lVert X_c - A_k \rVert_F^2 = \sum_{j > k} \sigma_j^2 = (n - 1) \sum_{j > k} \lambda_j . $$ {#eq:eym-reconstruction-error}
:::

::: proof
Vì $V^{\mathsf T} V_k$ là ma trận $r \times k$ có ma trận đơn vị ở trên và các số 0 ở dưới, nên $X_c V_k = U \Sigma V^{\mathsf T} V_k = U_k \Sigma_k$. Vậy $X_c V_k V_k^{\mathsf T} = U_k \Sigma_k V_k^{\mathsf T} = A_k$. Hàng $i$ của $X_c - X_c V_k V_k^{\mathsf T}$ là $\bigl( (x_i - \bar x) - V_k V_k^{\mathsf T} (x_i - \bar x) \bigr)^{\mathsf T} = (x_i - \hat x_i)^{\mathsf T}$. Vậy tổng ở vế trái là $\lVert X_c - A_k \rVert_F^2$. Bây giờ $X_c - A_k = \sum_{j > k} \sigma_j u_j v_j^{\mathsf T}$ là một SVD với các giá trị kỳ dị $\sigma_{k+1}, \dots, \sigma_r$, và @thm:norm-sigma cho $\sum_{j > k} \sigma_j^2$. Dạng cuối cùng là @eq:eym-s-from-svd.
:::

::: lean prop:eym-reconstruction-error
:::

Đây lại là @thm:best-subspace, với phép dựng lại thay cho phép chiếu. Sai số tương đối của toàn bộ dữ liệu là $\lVert X_c - A_k \rVert_F / \lVert X_c \rVert_F$. Bình phương của nó là phần phương sai mà $k$ thành phần đầu tiên không mang.

@fig:eym-reconstruction dựng lại một chữ số không. Điểm thứ nhất của nó là $-1.26$, nhỏ so với điểm thứ hai $-21.27$. Vậy một thành phần trả lại gần như chữ số trung bình, và hai thành phần đã vẽ ra vòng tròn. Với 20 thành phần, sai số bằng một phần tư khoảng cách tới ảnh trung bình.

::: figure fig:eym-reconstruction {fig=c5-eym-reconstruction width=0.95}
Ảnh đầu tiên của các chữ số, một chữ số không (trái), và các bản dựng lại $\hat x$ của nó từ $k = 1, 2, 5, 10$ và 20 thành phần. Các sai số tương đối $\lVert x - \hat x \rVert / \lVert x - \bar x \rVert$ là 1.00, 0.74, 0.48, 0.38 và 0.26. Hai điểm đầu tiên của ảnh là $-1.26$ và $-21.27$.
:::

## Vì sao chương trình dùng SVD

Các trị riêng của $S$ và SVD của $X_c$ cho cùng các thành phần trong số học chính xác. Trong dấu phẩy động chúng khác nhau. Một SVD ổn định ngược tìm mỗi $\sigma_j$ với sai số tuyệt đối cỡ $u \sigma_1$, trong đó $u$ là đơn vị làm tròn (@thm:svdc-perturbation). Vậy $\lambda_j$ ra với sai số tương đối $u \sigma_1 / \sigma_j$. Để lập $S$ ta làm tròn các phần tử của nó, với sai số cỡ $u \lVert S \rVert_2 = u \lambda_1$. Khi đó ngay cả một chương trình trị riêng hoàn hảo cũng chỉ tìm được $\lambda_j$ với sai số tương đối $u \lambda_1 / \lambda_j = u (\sigma_1 / \sigma_j)^2$.

Việc lập $S$ bình phương tỉ số này. Với $\sigma_1 / \sigma_j = 10^6$ và $u \approx 10^{-16}$, SVD cho $\lambda_j$ tới khoảng 10 chữ số và con đường qua $S$ cho tới khoảng 4. SVD rút gọn tốn $O(np \min(n, p))$ phép toán, cùng cấp với việc lập $S$ khi $n \ge p$. Vậy chương trình không bao giờ lập $S$.

::: algorithm alg:eym-pca (Các thành phần chính qua SVD rút gọn)
1. $\bar x \leftarrow$ các trung bình cột của $X$
2. $X_c \leftarrow X - \mathbf{1} \bar x^{\mathsf T}$
3. tính SVD rút gọn $X_c = U \Sigma V^{\mathsf T}$ bằng phép song chéo hóa và thuật toán Golub-Reinsch (@alg:svdc-bidiagonalize, @alg:svdc-golub-reinsch)
4. với $j = 1, \dots, r$:
5. | nếu phần tử có trị tuyệt đối lớn nhất của $v_j$ là âm: $v_j \leftarrow -v_j$ và $u_j \leftarrow -u_j$
6. $\lambda_j \leftarrow \sigma_j^2 / (n - 1)$ với mỗi $j$
7. trả về $\bar x$, $V$, các $\lambda_j$ và các điểm $U_k \Sigma_k$
:::

Hàm `PCA` của gói `pca` thực hiện các dòng 1 đến 6. Nó gọi `svd.SVD` của gói `examples/C3/svd`, chương trình của C3 Chương 5.

```go file=examples/C5/pca/pca.go region=eym-pca
Xc, m := Centre(X)
U, sigma, V, _, err := svd.SVD(Xc)
if err != nil {
    return nil, err
}
for j := range sigma {
    big := 0
    for i := 1; i < V.Rows; i++ {
        if math.Abs(V.At(i, j)) > math.Abs(V.At(big, j)) {
            big = i
        }
    }
    if V.At(big, j) < 0 {
        for i := 0; i < V.Rows; i++ {
            V.Set(i, j, -V.At(i, j))
        }
        for i := 0; i < U.Rows; i++ {
            U.Set(i, j, -U.At(i, j))
        }
    }
}
lam := make([]float64, len(sigma))
for j, s := range sigma {
    lam[j] = s * s / float64(X.Rows-1)
}
```

Phép kiểm thử `TestIrisEigenvalues` chạy nó trên 150 bông hoa diên vĩ của `bezdekIris.data` [@fisher1936; @anderson1935; @bezdek1999]. Nó tìm được các trị riêng 4.2282, 0.2427, 0.0782 và 0.0238. Thành phần thứ nhất mang 92.46 phần trăm phương sai, và @exr:eym-iris-share đề nghị bạn kiểm tra điều này.

## Nhiều biến hơn số hàng

Một nghiên cứu biểu hiện gen có thể có $n = 100$ mẫu và $p = 20000$ gen. Khi đó $S$ có cấp 20000, trong khi dữ liệu có hạng nhiều nhất 99. Các hàng cho một ma trận nhỏ mang cùng thông tin, ma trận Gram của các hàng đã quy tâm từ Chương 1 của tập này.

::: proposition prop:eym-gram-trick (Ma trận Gram của các hàng đã quy tâm)
Cho $G = X_c X_c^{\mathsf T} \in \mathbb{R}^{n \times n}$. Khi đó $G = U \Sigma^2 U^{\mathsf T}$, nên các trị riêng khác không của $G$ là $\sigma_1^2, \dots, \sigma_r^2$, với các vectơ riêng $u_1, \dots, u_r$. Với $j \le r$, các vectơ tải và các điểm là
$$ v_j = \frac{1}{\sigma_j} X_c^{\mathsf T} u_j , \qquad X_c v_j = \sigma_j u_j . $$ {#eq:eym-gram-trick}
Việc lập $G$ và tìm các trị riêng của nó tốn $O(n^2 p + n^3)$ phép toán, so với $O(n p^2 + p^3)$ cho $S$.
:::

::: lean prop:eym-gram-trick
:::

Chứng minh khai triển SVD rút gọn ra (@exr:eym-gram-trick). Với các gen, bài toán trị riêng có cấp 100 thay vì 20000. Mệnh đề này quan trọng hơn chi phí của nó gợi ý. Các điểm chỉ phụ thuộc vào dữ liệu qua các tích trong của các hàng đã quy tâm. @sec:eym-mds dùng điều này để đặt các điểm khi chỉ biết khoảng cách giữa chúng.

## Dạng biến phân

A1 tìm các hướng chính từng hướng một. Hai kết quả của A2 và C3 cho cả $k$ hướng cùng một lúc. Thương Rayleigh $R_S(v) = v^{\mathsf T} S v / v^{\mathsf T} v$ là phương sai dọc theo đường thẳng của $v \ne 0$. Định lý Courant-Fischer (@thm:man-courant-fischer) nói rằng
$$ \lambda_k = \max_{\dim \mathcal{V} = k} \; \min_{v \in \mathcal{V}, \, v \ne 0} R_S(v) . $$ {#eq:eym-courant-fischer}
Vậy $\lambda_k$ là phương sai lớn nhất mà mọi đường thẳng của một không gian con số chiều $k$ nào đó chắc chắn có. Không gian con đạt được nó là bao tuyến tính của $V_k$.

Tổng các phương sai cũng có một dạng cực đại. Ky Fan chứng minh [@fan1951] rằng với $S$ đối xứng và $1 \le k \le p$,
$$ \max \bigl\{ \operatorname{tr}(W^{\mathsf T} S W) : W \in \mathbb{R}^{p \times k}, \; W^{\mathsf T} W = I_k \bigr\} = \lambda_1 + \dots + \lambda_k , $$ {#eq:eym-trace-max}
với cực đại đạt tại $W = V_k$. Vết $\operatorname{tr}(W^{\mathsf T} S W) = \lVert X_c W \rVert_F^2 / (n - 1)$ là phương sai của các hình chiếu lên bao tuyến tính của $W$. Theo định lý Pythagoras, $\lVert X_c \rVert_F^2$ bằng phần hình chiếu này cộng với các bình phương khoảng cách tới bao tuyến tính. Vậy @eq:eym-trace-max là @thm:best-subspace dưới một dạng khác.

::: check chk:eym-svd
1. Một ma trận dữ liệu đã quy tâm với $n = 10$ hàng có các giá trị kỳ dị 6, 3 và 0. Hãy tìm các trị riêng của $S$ và tỉ lệ của thành phần thứ nhất.
2. Một chương trình đổi dấu $v_j$. Vì sao nó cũng phải đổi dấu $u_j$?
3. Dữ liệu có $n = 50$ hàng và $p = 10000$ cột. Con đường của @prop:eym-gram-trick chéo hóa ma trận nào, cấp bao nhiêu?
:::
