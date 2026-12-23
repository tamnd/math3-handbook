---
title: "Phép co giãn đa chiều cổ điển"
source: content/C5-data-analysis/03-pca/06-eym-mds.md
source_hash: "fcfde2fe"
translator: agent
reviewed_by: ""
---

Đôi khi dữ liệu không phải là các điểm mà là các khoảng cách: thời gian di chuyển giữa các thành phố, hay độ bất tương đồng mà người ta báo cáo giữa các cặp màu. Khi đó nhiệm vụ là đặt $n$ điểm $y_1, \dots, y_n$ vào $\mathbb{R}^k$ sao cho khoảng cách giữa chúng khớp với các khoảng cách đã cho. Chương 1 của tập này đã chỉ ra rằng bình phương khoảng cách giữa các điểm xác định ma trận Gram của các điểm đã quy tâm. Mục này biến nhận xét đó thành một phương pháp và chứng minh rằng phương pháp đó là tối ưu.

Cho $D$ là một ma trận đối xứng $n \times n$ có đường chéo bằng không và các phần tử $d_{ij} \ge 0$, mà ta đọc là bình phương của các độ bất tương đồng. $D$ là một ma trận khoảng cách Euclid nếu có các điểm $y_1, \dots, y_n$ trong một $\mathbb{R}^k$ nào đó với $d_{ij} = \lVert y_i - y_j \rVert^2$ với mọi $i, j$. Cho $J = I - \frac1n \mathbf{1} \mathbf{1}^{\mathsf T}$ là ma trận quy tâm, nên $J \mathbf{1} = 0$ và $J y$ là $y$ trừ đi trung bình của nó.

## Quy tâm kép

::: definition def:eym-double-centring (Quy tâm kép)
Phép **quy tâm kép** của một ma trận đối xứng $n \times n$ $D$ là ma trận $B = -\frac12 J D J$.
:::

::: lean def:eym-double-centring
:::

Cho $r_i = \frac1n \sum_l d_{il}$ là các trung bình hàng của $D$ và $m = \frac{1}{n^2} \sum_{i, l} d_{il}$ là trung bình của nó. Nhân khai triển $J D J$ cho
$$ b_{ij} = -\tfrac12 \bigl( d_{ij} - r_i - r_j + m \bigr) . $$ {#eq:eym-double-centre}
Vậy phép quy tâm kép trừ đi các trung bình hàng và cột, rồi cộng lại trung bình chung. Mỗi hàng và mỗi cột của $B$ có tổng bằng 0, vì $B \mathbf{1} = -\frac12 J D J \mathbf{1} = 0$. Do đó $B$ luôn có trị riêng 0 với vectơ riêng $\mathbf{1}$.

::: theorem thm:eym-torgerson (Torgerson và Schoenberg)
Cho $D$ là một ma trận đối xứng $n \times n$ có đường chéo bằng không, và $B = -\frac12 J D J$. Khi đó $D$ là một ma trận khoảng cách Euclid khi và chỉ khi $B$ nửa xác định dương. Trong trường hợp đó, $k$ nhỏ nhất mà với nó tồn tại các điểm trong $\mathbb{R}^k$ là $\operatorname{rank} B$. Các điểm là các hàng của $Y = Q_r \Lambda_r^{1/2}$, trong đó $B = Q \Lambda Q^{\mathsf T}$ với các trị riêng theo thứ tự giảm dần và $r = \operatorname{rank} B$.
:::

::: proof
Cho $d_{ij} = \lVert y_i - y_j \rVert^2$ với các hàng $y_i^{\mathsf T}$ của một ma trận $n \times k$ $Y$, và đặt $c_i = \lVert y_i \rVert^2$. Khi đó $d_{ij} = c_i + c_j - 2 y_i^{\mathsf T} y_j$, nên $D = c \mathbf{1}^{\mathsf T} + \mathbf{1} c^{\mathsf T} - 2 Y Y^{\mathsf T}$. Vì $J \mathbf{1} = 0$, ta được $J D J = -2 J Y Y^{\mathsf T} J$, và $B = (JY)(JY)^{\mathsf T}$ nửa xác định dương. Hạng của nó không vượt quá $k$, nên $k \ge \operatorname{rank} B$.

Ngược lại, cho $B$ nửa xác định dương, và $Y = Q_r \Lambda_r^{1/2}$. Khi đó $Y Y^{\mathsf T} = Q_r \Lambda_r Q_r^{\mathsf T} = B$, nên $y_i^{\mathsf T} y_j = b_{ij}$. Theo @eq:eym-double-centre với $d_{ii} = d_{jj} = 0$,
$$ \lVert y_i - y_j \rVert^2 = b_{ii} + b_{jj} - 2 b_{ij} = -\tfrac12 \bigl( (-2 r_i + m) + (-2 r_j + m) - 2 (d_{ij} - r_i - r_j + m) \bigr) = d_{ij} . $$
Vậy các hàng của $Y$ là các điểm trong $\mathbb{R}^r$ có bình phương khoảng cách là $D$.
:::

::: lean thm:eym-torgerson
:::

W. Torgerson đưa ra phương pháp này năm 1952 [@torgerson1952]. Tiêu chuẩn thì cũ hơn: I. Schoenberg chứng minh nó năm 1935 [@schoenberg1935], và G. Young cùng A. Householder phát biểu nó với $B$ năm 1938 [@younghouseholder1938]. Định lý cho một phép thử dễ chạy. Tính các trị riêng của $B$, và tìm xem có trị riêng âm nào không.

## Phép nhúng tốt nhất

Khi $D$ không phải Euclid, hoặc khi ta muốn ít chiều, ta giữ các trị riêng lớn nhất.

::: definition def:eym-classical-mds (Phép co giãn đa chiều cổ điển)
Cho $D$ là một ma trận đối xứng $n \times n$ có đường chéo bằng không và $B = -\frac12 J D J = Q \Lambda Q^{\mathsf T}$, với $\lambda_1 \ge \dots \ge \lambda_n$ và $\lambda_k > 0$. **Phép co giãn đa chiều cổ điển** trong số chiều $k$ đặt đối tượng $i$ tại hàng $i$ của
$$ Y_k = Q_k \Lambda_k^{1/2} \in \mathbb{R}^{n \times k} . $$ {#eq:eym-mds}
:::

::: lean def:eym-classical-mds
:::

Phương pháp này cũng được gọi là co giãn cổ điển hay MDS cổ điển. Tính tối ưu của nó là một trường hợp của @thm:eym-mirsky-approximation cho ma trận $B$.

::: theorem thm:eym-mds-optimal (Co giãn cổ điển là tối ưu) {lean="none: Mathlib has no Eckart-Young theorem for the best approximation of low rank in the Frobenius norm, on which classical scaling rests"}
Trong bối cảnh của @def:eym-classical-mds, trong mọi ma trận đối xứng nửa xác định dương $n \times n$ $G$ có hạng không vượt quá $k$, ma trận $G = Y_k Y_k^{\mathsf T}$ làm cho $\lVert B - G \rVert_F$ nhỏ nhất, và
$$ \min_G \lVert B - G \rVert_F^2 = \sum_{j > k} \lambda_j^2 . $$ {#eq:eym-mds-optimal}
Nếu $D$ chứa bình phương khoảng cách giữa các hàng của một ma trận dữ liệu $X$, thì $B = X_c X_c^{\mathsf T}$, và $Y_k$ cho các điểm thành phần chính $U_k \Sigma_k = X_c V_k$. Nếu $\sigma_1 > \dots > \sigma_k > \sigma_{k+1}$, hai thứ này trùng nhau sai khác dấu của các cột.
:::

::: proof
Tách $B = B_+ - B_-$ với $B_+ = \sum_{\lambda_j > 0} \lambda_j q_j q_j^{\mathsf T}$ và $B_- = \sum_{\lambda_j < 0} (-\lambda_j) q_j q_j^{\mathsf T}$. Cả hai đều nửa xác định dương, và $\operatorname{tr}(B_+ B_-) = 0$. Với $G$ nửa xác định dương có hạng không vượt quá $k$,
$$ \lVert B - G \rVert_F^2 = \lVert B_+ - G \rVert_F^2 + \lVert B_- \rVert_F^2 + 2 \operatorname{tr}(G B_-) \ge \lVert B_+ - G \rVert_F^2 + \lVert B_- \rVert_F^2 , $$
vì $\operatorname{tr}(G B_-) = \operatorname{tr}(B_-^{1/2} G B_-^{1/2}) \ge 0$. Các giá trị kỳ dị của $B_+$ là các trị riêng dương của nó. Theo @thm:eym-mirsky-approximation trong chuẩn Frobenius, $\lVert B_+ - G \rVert_F^2 \ge \sum_{j > k, \, \lambda_j > 0} \lambda_j^2$. Vì $\lambda_k > 0$, mọi $\lambda_j$ âm đều có $j > k$, nên cộng hai cận lại được $\sum_{j > k} \lambda_j^2$. Với $G = Y_k Y_k^{\mathsf T} = Q_k \Lambda_k Q_k^{\mathsf T}$ ta có $B - G = \sum_{j > k} \lambda_j q_j q_j^{\mathsf T}$, đạt đúng cận này.

Nếu $D$ đến từ các hàng của $X$, phần đầu của chứng minh @thm:eym-torgerson cho $B = (JX)(JX)^{\mathsf T} = X_c X_c^{\mathsf T} = U \Sigma^2 U^{\mathsf T}$. Vậy $\lambda_j = \sigma_j^2$. Nếu $\sigma_1 > \dots > \sigma_k > \sigma_{k+1}$, mỗi trị riêng $\lambda_j$ với $j \le k$ là đơn, nên $q_j = \pm u_j$. Khi đó $Y_k = U_k \Sigma_k$ sai khác các dấu này, và đó chính là $X_c V_k$ theo @eq:eym-scores.
:::

Vậy các thành phần chính và phép co giãn cổ điển là một phương pháp nhìn từ hai phía. Các thành phần chính bắt đầu từ ma trận $p \times p$ $X_c^{\mathsf T} X_c$, còn phép co giãn cổ điển bắt đầu từ ma trận $n \times n$ $X_c X_c^{\mathsf T}$, như trong @prop:eym-gram-trick. J. Gower nêu ra mối liên hệ này năm 1966 và gọi kết quả là các tọa độ chính [@gower1966].

## Thuật toán

::: algorithm alg:eym-mds (Co giãn cổ điển)
1. $r_i \leftarrow \frac1n \sum_l d_{il}$ với mỗi $i$, và $m \leftarrow \frac1n \sum_i r_i$
2. $b_{ij} \leftarrow -\frac12 (d_{ij} - r_i - r_j + m)$ với mọi $i, j$
3. tính $B = Q \Lambda Q^{\mathsf T}$ bằng phương pháp Jacobi tuần hoàn (@alg:jacobi-eigen)
4. sắp xếp các trị riêng theo thứ tự giảm dần, cùng với các vectơ riêng của chúng
5. nếu $\lambda_k \le 0$: dừng với một lỗi
6. trả về các $\lambda_j$ và $Y_k$, có cột $j$ là $\sqrt{\lambda_j} \, q_j$
:::

Các dòng 1 và 2 tốn $O(n^2)$ phép tính, và mỗi vòng quét của phương pháp Jacobi tốn $O(n^3)$. Hàm `MDS` của gói `pca` gọi `JacobiEig` của gói `examples/C1/eigen`.

```go file=examples/C5/pca/pca.go region=eym-mds
B := DoubleCentre(D)
l, V, _ := eigen.JacobiEig(B, 1e-15)
idx := make([]int, len(l))
for i := range idx {
    idx[i] = i
}
sort.Slice(idx, func(a, b int) bool { return l[idx[a]] > l[idx[b]] })
lam = make([]float64, len(l))
for i, j := range idx {
    lam[i] = l[j]
}
if k > 0 && lam[k-1] <= 0 {
    return lam, nil, ErrNegative
}
Y = make([][]float64, len(B))
for i := range Y {
    Y[i] = make([]float64, k)
    for j := 0; j < k; j++ {
        Y[i][j] = math.Sqrt(lam[j]) * V[i][idx[j]]
    }
}
```

Phép kiểm thử `TestMDSRecovers` đặt 12 điểm ngẫu nhiên của $\mathbb{R}^3$ vào chỗ từ bình phương khoảng cách giữa chúng. Nó tìm được $\lambda_4 = 0$ với sai số $10^{-10} \lambda_1$, và các điểm mới có các khoảng cách cũ với sai số $10^{-10}$.

## Hai mươi thành phố

Tệp `cities.csv` liệt kê 20 thành phố lớn trên sáu châu lục cùng vĩ độ và kinh độ của chúng, lấy từ GeoNames [@geonames]. Trên một mặt cầu bán kính 6371 km ta tính các khoảng cách theo đường tròn lớn, tức độ dài của các đường ngắn nhất trên mặt cầu, và bình phương chúng để được $D$. $D$ có phải là một ma trận khoảng cách Euclid không?

Không phải. Ma trận $B$ có 10 trị riêng dương, 9 trị riêng âm và trị riêng không ứng với $\mathbf{1}$. Theo @thm:eym-torgerson không có các điểm nào trong bất kỳ $\mathbb{R}^k$ nào có các khoảng cách này. Hai trị riêng lớn nhất giữ 75.07 phần trăm tổng các trị riêng dương, và ba trị riêng lớn nhất giữ 95.42 phần trăm. Phép kiểm thử `TestCities` kiểm tra các dấu và tỉ lệ 75.07 phần trăm.

@fig:eym-cities vẽ cấu hình $Y_2$. Các châu lục hiện ra đúng chỗ của chúng, nhưng bản đồ bị méo. Mặt phẳng không chứa được một mặt cầu, nên phương pháp ép một số cặp lại gần và kéo giãn một số cặp khác. London và Lagos cách nhau 5020 km trên Trái Đất nhưng chỉ cách nhau 668 km trên bản đồ. Sydney và Auckland, cách nhau 2156 km, rơi vào hai chỗ cách nhau 3575 km. Ở ô bên phải, phần lớn các cặp nằm gần đường bằng nhau, còn các cặp bị ép rơi xuống xa phía dưới nó.

::: figure fig:eym-cities {fig=c5-eym-cities width=0.95}
Phép co giãn cổ điển của 20 thành phố từ bình phương khoảng cách theo đường tròn lớn trên một mặt cầu bán kính 6371 km. Trái: cấu hình $Y_2$ trong mặt phẳng, kèm tên thành phố. Phải: 190 khoảng cách trong mặt phẳng so với các khoảng cách theo đường tròn lớn, cùng đường bằng nhau. London và Lagos, cách nhau 5020 km, rơi vào hai chỗ cách nhau 668 km. Sydney và Auckland, cách nhau 2156 km, rơi vào hai chỗ cách nhau 3575 km.
:::

Các khoảng cách theo dây cung, tức các đoạn thẳng xuyên qua Trái Đất giữa các thành phố, thì khác. Chúng là khoảng cách giữa các điểm của $\mathbb{R}^3$. Vậy $B$ có hạng 3, và phép co giãn cổ điển trong số chiều 3 cho lại các khoảng cách với sai số $10^{-9}$ km.

::: check chk:eym-mds
1. Hãy tìm phép quy tâm kép $B$ của $D = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$, và hai điểm mà phép co giãn cổ điển cho trong số chiều 1.
2. Vì sao $B$ luôn có trị riêng 0?
3. $D$ chứa bình phương khoảng cách giữa 100 điểm của $\mathbb{R}^5$. Hạng lớn nhất có thể của $B$ là bao nhiêu?
:::
