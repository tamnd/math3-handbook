---
title: "Thuật toán soft-impute"
source: content/C5-data-analysis/12-matrix-completion/05-mcp-soft-impute.md
source_hash: "ffeb749b"
translator: agent
reviewed_by: ""
---

Dữ liệu có nhiễu, và các chữ số chỉ gần với hạng thấp. Vì vậy ta không đòi $Z$ khớp với các mẫu. Ta đánh đổi mức khớp với chuẩn hạt nhân, như lasso đánh đổi mức khớp với chuẩn 1.

## Phương pháp

Với $\lambda > 0$, đặt
$$ f(Z) = \tfrac12 \lVert P_\Omega(Y - Z) \rVert_F^2 + \lambda \lVert Z \rVert_* . $$ {#eq:mcp-objective}
Hàm này lồi, và nó có một điểm cực tiểu vì $f(Z) \ge \lambda \lVert Z \rVert_*$ tăng không bị chặn. Viết $f^*$ cho giá trị nhỏ nhất của nó.

::: definition def:mcp-soft-impute (Thuật toán soft-impute)
Cho $Y \in \mathbb{R}^{m \times n}$, $\Omega$ là một tập các vị trí và $\lambda > 0$. **Thuật toán soft-impute** bắt đầu từ một ma trận $Z_0$ và lặp lại
$$ Z_{k+1} = \mathcal{D}_\lambda \big( P_\Omega(Y) + P_{\Omega^\perp}(Z_k) \big) . $$
:::

::: lean def:mcp-soft-impute
:::

Mỗi bước điền vào các phần tử bị ẩn bằng dự đoán hiện tại và ngưỡng hóa các giá trị kỳ dị của ma trận đầy đủ. Tại $Z = 0$ bước đầu tiên là $\mathcal{D}_\lambda(P_\Omega(Y))$, bằng $0$ khi $\lambda \ge \lambda_{\max} = \lVert P_\Omega(Y) \rVert_2$. Vậy $0$ là một điểm bất động, và là điểm cực tiểu, với mọi tham số phạt lớn hơn.

::: theorem thm:mcp-soft-impute (Thuật toán soft-impute làm giảm hàm mục tiêu) {lean="none: thư viện này chỉ có tính giảm với một giả thiết về phép ngưỡng mà nó chưa chứng minh"}
Cho $(Z_k)$ là các điểm lặp của soft-impute từ một $Z_0$ bất kỳ. Khi đó:

1. $f(Z_{k+1}) \le f(Z_k) - \frac12 \lVert Z_{k+1} - Z_k \rVert_F^2$ với mỗi $k$;
2. $\sum_{k \ge 0} \lVert Z_{k+1} - Z_k \rVert_F^2 \le 2 (f(Z_0) - f^*)$;
3. một điểm bất động của bước lặp cực tiểu hóa $f$, và mỗi điểm giới hạn của $(Z_k)$ cũng vậy, các điểm giới hạn này tồn tại.
:::

::: proof
*Phần 1.* Đặt $A_k = P_\Omega(Y) + P_{\Omega^\perp}(Z_k)$ và $Q_k(Z) = \frac12 \lVert A_k - Z \rVert_F^2 + \lambda \lVert Z \rVert_*$. Hai phần của $A_k - Z$ nằm trên $\Omega$ và bên ngoài $\Omega$, nên
$$ Q_k(Z) = f(Z) + \tfrac12 \lVert P_{\Omega^\perp}(Z_k - Z) \rVert_F^2 \ge f(Z) , \qquad Q_k(Z_k) = f(Z_k) . $$
Theo @thm:mcp-svt, $Z_{k+1}$ cực tiểu hóa $Q_k$, và theo @prop:prox-characterization $G = A_k - Z_{k+1} \in \lambda \partial \lVert Z_{k+1} \rVert_*$. Vậy $\lambda \lVert Z \rVert_* \ge \lambda \lVert Z_{k+1} \rVert_* + \langle G, Z - Z_{k+1} \rangle$, trong khi $\frac12 \lVert A_k - Z \rVert_F^2 = \frac12 \lVert G \rVert_F^2 - \langle G, Z - Z_{k+1} \rangle + \frac12 \lVert Z - Z_{k+1} \rVert_F^2$. Cộng lại ta được $Q_k(Z) \ge Q_k(Z_{k+1}) + \frac12 \lVert Z - Z_{k+1} \rVert_F^2$. Tại $Z = Z_k$,
$$ f(Z_k) = Q_k(Z_k) \ge Q_k(Z_{k+1}) + \tfrac12 \lVert Z_k - Z_{k+1} \rVert_F^2 \ge f(Z_{k+1}) + \tfrac12 \lVert Z_k - Z_{k+1} \rVert_F^2 . $$

*Phần 2.* Cộng phần 1 theo $k = 0, \dots, K - 1$ và dùng $f(Z_K) \ge f^*$.

*Phần 3.* $Z$ là một điểm bất động khi $Z = \mathcal{D}_\lambda(P_\Omega(Y) + P_{\Omega^\perp}(Z))$. Theo @thm:mcp-svt và @prop:prox-characterization, điều này đúng khi và chỉ khi $P_\Omega(Y - Z) \in \lambda \partial \lVert Z \rVert_*$. Gradient của số hạng thứ nhất của $f$ là $-P_\Omega(Y - Z)$, nên điều này nói rằng $0 \in \partial f(Z)$ theo @prop:cvxf-subdifferential-rules, và $Z$ cực tiểu hóa $f$ theo @prop:cvxf-optimality-subgradient. Theo phần 1, $\lambda \lVert Z_k \rVert_* \le f(Z_0)$, nên các điểm lặp bị chặn và có điểm giới hạn. Cho $Z_{k_j} \to \bar Z$. Bước lặp $T$ liên tục, vì $\mathcal{D}_\lambda$ không giãn chặt theo @thm:prox-firmly-nonexpansive. Theo phần 2, $Z_{k_j + 1} - Z_{k_j} \to 0$, nên $T(\bar Z) = \lim T(Z_{k_j}) = \lim Z_{k_j + 1} = \bar Z$, một điểm bất động.
:::

## Đường đi theo tham số phạt

Ta không biết trước $\lambda$ tốt nhất. Ta giải với một dãy tham số phạt giảm dần và bắt đầu mỗi lần chạy từ nghiệm của lần chạy trước. Một nghiệm tại $\lambda$ lớn có hạng thấp, nên các lần chạy đầu rẻ.

::: algorithm alg:mcp-soft-impute (Thuật toán soft-impute dọc theo một đường đi)
Đầu vào: $Y$ và mặt nạ của $\Omega$, các tham số phạt $\lambda_1 > \dots > \lambda_L$, một dung sai $\varepsilon$ và một giới hạn số bước $K$.
1. $Z \leftarrow 0$
2. với $l = 1, \dots, L$: lặp lại $Z' \leftarrow \mathcal{D}_{\lambda_l}(P_\Omega(Y) + P_{\Omega^\perp}(Z))$, rồi $Z \leftarrow Z'$, cho tới khi $\lVert Z' - Z \rVert_F^2 \le \varepsilon \lVert Z \rVert_F^2$ với $Z$ cũ hoặc sau $K$ bước
3. trả về các nghiệm $Z_{\lambda_1}, \dots, Z_{\lambda_L}$
:::

Hàm `SoftImpute` của gói `complete` chạy bước 2 cho một tham số phạt. Vòng lặp của nó như sau:

```go file=examples/C5/complete/complete.go region=mcp-soft-impute
Zn, k, nuc := SVT(Fill(Y, M, Z), lam)
res.Objs = append(res.Objs, Objective(Y, M, Zn, lam, nuc))
d, z := 0.0, 0.0
for i, row := range Zn {
    for j, v := range row {
        d += (v - Z[i][j]) * (v - Z[i][j])
        z += Z[i][j] * Z[i][j]
    }
}
Z = Zn
res.Steps, res.Rank = it, k
if d <= tol*z {
    break
}
```

`Fill` tạo ra $P_\Omega(Y) + P_{\Omega^\perp}(Z)$, và `Path` chạy các tham số phạt $\lambda_j = \lambda_{\max} \, 0.7^j$ với $j = 1, \dots, 14$, với $\varepsilon = 10^{-9}$ và $K = 2000$.

## Các chữ số

Ta quy tâm các chữ số của @sec:mcp-opening tại $f = \frac12$ bằng trung bình của các phần tử quan sát được trong mỗi cột và hoàn thiện $Y$, ma trận đã quy tâm. Khi đó $\lambda_{\max} = 308.75$. @fig:mcp-soft-impute chạy soft-impute từ $Z_0 = 0$ tại $\lambda_7 = 25.43$. Giá trị đầu tiên là $f(Z_1) = 152889.3$, giá trị nhỏ nhất là $f^* = 142162.45$, và nghiệm có hạng 48. Hàm mục tiêu giảm ở mỗi bước, như phần 1 khẳng định, và khoảng cách tới giá trị tối ưu xuống dưới $10^{-2}$ sau 100 bước.

::: figure fig:mcp-soft-impute {fig=c5-mcp-soft-impute width=0.85}
Khoảng cách $f(Z_k) - f^*$ của soft-impute từ $Z_0 = 0$ trên các chữ số đã quy tâm tại $f = \frac12$ và $\lambda_7 = 25.43$, theo thang lôgarit.
:::

Dọc theo đường đi, cả 14 lần chạy tổng cộng mất 257 bước, và các khởi động ấm làm cho phần lớn các lần chạy ngắn. @fig:mcp-path cho thấy căn bậc hai của sai số bình phương trung bình, tính theo mức xám. Tại $\lambda_1 = 216.13$ nghiệm có hạng 4 và sai số 4.014 trên các phần tử bị ẩn, so với 4.332 của trung bình cột. Tại $\lambda_3 = 105.90$ nghiệm có hạng 16 và sai số 3.412. Tại $\lambda_{14} = 2.09$ nghiệm có hạng 57, sai số 3.171 trên các phần tử bị ẩn và 0.066 trên các phần tử quan sát được. Các tham số phạt nhỏ khớp các mẫu gần như chính xác nhưng cải thiện được ít trên các phần tử bị ẩn, vì các chữ số không có hạng thấp.

::: figure fig:mcp-path {fig=c5-mcp-path width=0.85}
Căn bậc hai của sai số bình phương trung bình của soft-impute trên các phần tử bị ẩn và trên các phần tử quan sát được của các chữ số tại $f = \frac12$ dọc theo đường đi, theo $\lambda$ trên thang lôgarit. Đường nét đứt là trung bình cột.
:::

Một ma trận mô phỏng có hành vi khác. Cho $M = A B^{\mathsf T}$ cỡ $200 \times 200$ và hạng 5, với $A$ và $B$ có các phần tử phân phối chuẩn tắc được rút với hạt giống 5, và quan sát nó với mặt nạ có hạt giống 6 tại $q = 0.4$. Mặt nạ này giữ 16015 phần tử, gấp tám lần $5 \cdot 395 = 1975$ bậc tự do. Dọc theo đường đi $\lambda_{\max} 0.7^j$, với $\varepsilon = 10^{-12}$, sai số tương đối của toàn bộ ma trận là $1.0 \times 10^{-2}$ tại $j = 14$ và $3.7 \times 10^{-5}$ tại $j = 30$. Khi $\lambda \to 0$ các nghiệm tiến tới một nghiệm của @eq:mcp-nuclear-min, và sai số nhỏ cho thấy ở đây nghiệm đó là $M$.

::: check chk:mcp-soft-impute
1. Hãy chứng minh rằng $Z = 0$ là một điểm bất động của soft-impute khi $\lambda \ge \lVert P_\Omega(Y) \rVert_2$.
2. Vì sao phần 2 của @thm:mcp-soft-impute kéo theo $\lVert Z_{k+1} - Z_k \rVert_F \to 0$?
3. Vì sao sai số trên các phần tử quan sát được tiến tới 0 khi $\lambda \to 0$ trong khi sai số trên các phần tử bị ẩn thì không?
:::
