---
title: Lý thuyết SOR của Young
source: content/C3-numerical-linear-algebra/09-classical-iteration/04-cit-young.md
source_hash: "0f6a5796"
translator: agent
reviewed_by: ""
---

C1 đã cho tham số SOR tốt nhất với bài toán mẫu (@prop:itm-optimal-omega). Luận án năm 1950 của Young đã chứng minh công thức đó cho cả một lớp ma trận. Lớp này được xác định bởi đồ thị của ma trận và bởi thứ tự của các ẩn.

## Tính chất A và thứ tự nhất quán

::: definition def:cit-property-a (Tính chất A)
Một ma trận vuông $A$ có **tính chất A** nếu tập các chỉ số của nó tách thành hai tập $S_1$ và $S_2$ sao cho $a_{ij} \ne 0$ với $i \ne j$ kéo theo $i$ và $j$ nằm trong hai tập khác nhau.
:::

::: lean def:cit-property-a
:::

Vậy $A$ có tính chất A khi đồ thị của $A$ là đồ thị hai phía (@def:bipartite-graph). Với lưới, tô điểm $(i, j)$ màu đỏ khi $i + j$ chẵn và màu đen khi $i + j$ lẻ, như trên bàn cờ. Mỗi điểm kề của một điểm đỏ là điểm đen, nên ma trận 5 điểm có tính chất A. **Thứ tự đỏ đen** đánh số tất cả các điểm đỏ trước rồi đến tất cả các điểm đen.

::: definition def:cit-consistently-ordered (Thứ tự nhất quán)
Cho $A = D - L - U$ với $D$ khả nghịch. Với mọi số phức $\alpha \ne 0$, đặt
$$ J(\alpha) = \alpha D^{-1} L + \alpha^{-1} D^{-1} U . $$
Ma trận $A$ được **sắp thứ tự nhất quán** nếu các trị riêng của $J(\alpha)$, kể cả bội, không phụ thuộc vào $\alpha$.
:::

::: lean def:cit-consistently-ordered
:::

Ở đây $J(1) = G_J$. Với $\alpha = -1$ ta được $J(-1) = -G_J$, nên các trị riêng của $G_J$ đi theo cặp $\pm \mu$ với một ma trận sắp thứ tự nhất quán. Đó là tính đối xứng của @fig:cit-jacobi-spectrum. Khác với tính chất A, thứ tự nhất quán phụ thuộc vào thứ tự của các ẩn.

::: proposition prop:cit-red-black (Thứ tự đỏ đen)
Cho $A$ có tính chất A và đường chéo khác không, và đánh số các chỉ số của $S_1$ trước. Khi đó
$$ A = \begin{pmatrix} D_1 & -C \\ -E & D_2 \end{pmatrix} $$
với $D_1$ và $D_2$ là các ma trận đường chéo, và $A$ được sắp thứ tự nhất quán.
:::

::: proof
Một phần tử $a_{ij} \ne 0$ với $i \ne j$ nối $S_1$ với $S_2$, nên hai khối đường chéo là các ma trận đường chéo. Khi đó $D^{-1} L$ là khối $D_2^{-1} E$ dưới đường chéo và $D^{-1} U$ là khối $D_1^{-1} C$ trên đường chéo. Với $P = \operatorname{diag}(I, \alpha I)$,
$$ P \, G_J \, P^{-1} = \begin{pmatrix} 0 & \alpha^{-1} D_1^{-1} C \\ \alpha D_2^{-1} E & 0 \end{pmatrix} = J(\alpha) , $$
nên $J(\alpha)$ đồng dạng với $G_J$.
:::

::: lean prop:cit-red-black
:::

@fig:cit-red-black cho thấy thứ tự đỏ đen của lưới $7 \times 7$.

::: figure fig:cit-red-black {fig=c3-cit-red-black width=0.85}
Thứ tự đỏ đen trên lưới $7 \times 7$. (a) 25 điểm đỏ, nơi $i + j$ chẵn (tô đặc), và 24 điểm đen (rỗng); mỗi cạnh nối một điểm đỏ với một điểm đen. (b) Ma trận 5 điểm theo thứ tự đỏ đen, với các điểm đỏ đứng trước. Hai khối đường chéo, cỡ 25 và 24, là các ma trận đường chéo.
:::

Thứ tự tự nhiên theo từng hàng của lưới cũng là thứ tự nhất quán. Gán cho điểm $(i, j)$ mức $t = i + j$. Các điểm kề dưới $(i - 1, j)$ và $(i, j - 1)$ có mức $t - 1$, và các điểm kề trên có mức $t + 1$. Với $P$ là ma trận đường chéo của các số $\alpha^{i + j}$, các phần tử của $P G_J P^{-1}$ dưới đường chéo được nhân với $\alpha$ và các phần tử trên đường chéo được nhân với $\alpha^{-1}$. Vậy một lần nữa $J(\alpha) = P G_J P^{-1}$. @exr:cit-tridiagonal áp dụng cùng ý tưởng cho các ma trận ba đường chéo.

## Hệ thức của Young

::: theorem thm:cit-young (Young) {lean="none: chứng minh so sánh đa thức đặc trưng của ma trận SOR và ma trận Jacobi qua phép co giãn của def:cit-consistently-ordered, một phép tính định thức dài chưa được làm ở đây"}
Cho $A$ được sắp thứ tự nhất quán và $\omega \ne 0$. Một số $\lambda \ne 0$ là một trị riêng của $G_\omega$ khi và chỉ khi
$$ (\lambda + \omega - 1)^{2} = \lambda \, \omega^{2} \mu^{2} $$ {#eq:cit-young}
với một trị riêng $\mu$ nào đó của $G_J$.
:::

::: proof
Đặt $L_B = D^{-1} L$ và $U_B = D^{-1} U$. Khi đó $G_\omega = (I - \omega L_B)^{-1} \bigl( (1 - \omega) I + \omega U_B \bigr)$, và $\det(I - \omega L_B) = 1$, vì $L_B$ là tam giác dưới ngặt. Vậy
$$ \det(\lambda I - G_\omega) = \det\bigl( \lambda (I - \omega L_B) - (1 - \omega) I - \omega U_B \bigr) = \det\bigl( (\lambda + \omega - 1) I - \omega (\lambda L_B + U_B) \bigr) . $$
Cho $s$ là một căn bậc hai của $\lambda$. Khi đó $\lambda L_B + U_B = s J(s)$, và $J(s)$ có các trị riêng $\mu_1, \dots, \mu_n$ của $G_J$. Vậy
$$ \det(\lambda I - G_\omega) = \prod_{i=1}^{n} (\lambda + \omega - 1 - \omega s \mu_i) . $$
Do đó $\lambda$ là một trị riêng của $G_\omega$ khi và chỉ khi $\lambda + \omega - 1 = \omega s \mu$ với một trị riêng $\mu$ của $G_J$. Vì $-\mu$ là một trị riêng mỗi khi $\mu$ là trị riêng, điều này tương đương với @eq:cit-young.
:::

::: proposition prop:cit-gs-jacobi-square (Gauss-Seidel và Jacobi) {lean="none: đây là trường hợp omega = 1 của định lý Young, thm:cit-young, cũng chưa được phát biểu"}
Nếu $A$ được sắp thứ tự nhất quán thì $\rho(G_{GS}) = \rho(G_J)^{2}$.
:::

::: proof
Với $\omega = 1$, @eq:cit-young là $\lambda^{2} = \lambda \mu^{2}$, nên các trị riêng $\lambda \ne 0$ của $G_{GS}$ là các số $\mu^{2}$.
:::

Vậy với một ma trận sắp thứ tự nhất quán, Gauss-Seidel cần một nửa số bước của Jacobi. Điều này sắc hơn @thm:cit-stein-rosenberg, vốn chỉ cho $\rho(G_{GS}) \le \rho(G_J)$.

## Tham số tốt nhất

::: theorem thm:cit-best-omega (Tham số SOR tốt nhất) {lean="none: kết quả dựa trên định lý Young, thm:cit-young, cũng chưa được phát biểu, và trên việc khảo sát nghiệm của một phương trình bậc hai cho mỗi giá trị riêng của ma trận Jacobi"}
Cho $A$ được sắp thứ tự nhất quán, các trị riêng của $G_J$ là số thực, và $\rho_J = \rho(G_J) < 1$. Đặt
$$ \omega_{\mathrm{opt}} = \frac{2}{1 + \sqrt{1 - \rho_J^{2}}} . $$ {#eq:cit-omega-opt}
Với $0 < \omega < 2$,
$$ \rho(G_\omega) = \begin{cases} \frac{1}{4} \Bigl( \omega \rho_J + \sqrt{\omega^{2} \rho_J^{2} - 4(\omega - 1)} \Bigr)^{2} , & 0 < \omega \le \omega_{\mathrm{opt}} , \\ \omega - 1 , & \omega_{\mathrm{opt}} \le \omega < 2 . \end{cases} $$
Bán kính giảm trên $(0, \omega_{\mathrm{opt}}]$ và tăng trên $[\omega_{\mathrm{opt}}, 2)$, và giá trị nhỏ nhất của nó là $\omega_{\mathrm{opt}} - 1$.
:::

::: proof
Theo chứng minh của @thm:cit-young, các trị riêng $\lambda \ne 0$ là $\lambda = s^{2}$, trong đó $s$ là một nghiệm của
$$ s^{2} - \omega \mu s + (\omega - 1) = 0 $$
với một trị riêng $\mu \ge 0$ của $G_J$. Nếu $\omega^{2} \mu^{2} < 4(\omega - 1)$, hai nghiệm là hai số phức liên hợp có tích $\omega - 1$, nên $|\lambda| = |s|^{2} = \omega - 1$. Nếu không, các nghiệm là số thực, và nghiệm lớn hơn là $s = \frac{1}{2} \bigl( \omega \mu + \sqrt{\omega^{2} \mu^{2} - 4(\omega - 1)} \bigr)$. Nó tăng theo $\mu$, và $s^{2} \ge |\omega - 1|$, vì tích của hai nghiệm là $\omega - 1$. Vậy $|\lambda|$ lớn nhất đến từ $\mu = \rho_J$.

Phương trình $\omega^{2} \rho_J^{2} = 4(\omega - 1)$ có nghiệm nhỏ hơn là $\omega_{\mathrm{opt}}$. Với $\omega \ge \omega_{\mathrm{opt}}$, các nghiệm ứng với mọi $\mu$ đều là số phức hoặc nghiệm kép, nên $\rho(G_\omega) = \omega - 1$. Với $\omega \le \omega_{\mathrm{opt}}$, bán kính là $s^{2}$ với $\mu = \rho_J$, đó chính là công thức.

Về tính đơn điệu, đặt $f(s) = s^{2} - \omega \rho_J s + \omega - 1$. Khi đó $f(1) = \omega (1 - \rho_J) > 0$ và đỉnh của $f$ nằm tại $\omega \rho_J / 2 < 1$, nên nghiệm lớn hơn có $s < 1$. Lấy đạo hàm phương trình $f(s) = 0$ theo $\omega$:
$$ s' \, (2s - \omega \rho_J) = \rho_J s - 1 < 0 . $$
Với $\omega < \omega_{\mathrm{opt}}$ ta có $2s - \omega \rho_J > 0$, nên $s' < 0$. Tại $\omega_{\mathrm{opt}}$, nghiệm kép là $s = \omega_{\mathrm{opt}} \rho_J / 2$, và $s^{2} = \omega_{\mathrm{opt}} - 1$.
:::

Với $\omega \ge 2$, cận Kahan $\rho(G_\omega) \ge |\omega - 1|$ (@prop:itm-kahan-bound) cho thấy SOR không hội tụ. @fig:cit-young-map cho thấy hai trường hợp của chứng minh với lưới $7 \times 7$, trong đó $\rho_J = \cos(\pi/8)$ và $\omega_{\mathrm{opt}} = 1.446$.

::: figure fig:cit-young-map {fig=c3-cit-young-map width=0.85}
49 trị riêng của $G_\omega$ cho ma trận 5 điểm của lưới $7 \times 7$ trong mặt phẳng phức, cùng với đường tròn đơn vị. (a) Với $\omega = 1.2$, dưới $\omega_{\mathrm{opt}} = 1.446$, các trị riêng phức nằm trên đường tròn bán kính $\omega - 1 = 0.2$ và 13 trị riêng là số thực, lớn nhất tại 0.778. (b) Với $\omega = 1.7$, cả 49 trị riêng nằm trên đường tròn bán kính 0.7.
:::

Đường cong của @thm:cit-best-omega có sườn trái dốc và độ dốc 1 ở sườn phải, như @fig:cit-omega cho thấy. Một phỏng đoán $\omega$ hơi lớn quá tốn ít hơn một phỏng đoán hơi nhỏ quá. Với bài toán mẫu, $\rho_J = \cos \pi h$ cho $\sqrt{1 - \rho_J^{2}} = \sin \pi h$, nên
$$ \omega_{\mathrm{opt}} = \frac{2}{1 + \sin \pi h} , \qquad \omega_{\mathrm{opt}} - 1 = \frac{1 - \sin \pi h}{1 + \sin \pi h} \approx 1 - 2\pi h . $$

::: figure fig:cit-omega {fig=c3-cit-omega width=0.8}
Bán kính phổ của $G_\omega$ theo $\omega$ cho ma trận 5 điểm với $m = 15$, 31 và 63, từ @thm:cit-best-omega với $\rho_J = \cos \pi h$. Các chấm trên đường cong của $m = 15$ là các trị riêng được tính. Các điểm cực tiểu nằm tại $\omega = 1.67$, 1.82 và 1.91, trên đường thẳng $\omega - 1$.
:::

## Chương trình

Một lượt SOR đi qua các ẩn theo một thứ tự cho trước và cập nhật từng ẩn tại chỗ.

::: algorithm alg:cit-sor (Một lượt SOR)
1. với mỗi chỉ số $i$ theo thứ tự đó
2. | $s \leftarrow b_i - \sum_{j \ne i} a_{ij} x_j$
3. | $x_i \leftarrow x_i + \omega (s / a_{ii} - x_i)$
:::

```go file=examples/C3/classical/classical.go region=sor
for _, i := range order {
    s, d := b[i], 0.0
    for p := A.RowPtr[i]; p < A.RowPtr[i+1]; p++ {
        if j := A.Col[p]; j == i {
            d = A.Val[p]
        } else {
            s -= A.Val[p] * x[j]
        }
    }
    x[i] += omega * (s/d - x[i])
}
```

Với $\omega = 1$, lượt này là Gauss-Seidel. Theo thứ tự đỏ đen, các ẩn đỏ không phụ thuộc vào nhau, nên chúng có thể được cập nhật song song, rồi đến các ẩn đen. Trên lưới $31 \times 31$ với dung sai của @fig:cit-opening, SOR đỏ đen với $\omega_{\mathrm{opt}}$ cần 100 bước và Gauss-Seidel đỏ đen cần 1,449 bước, so với 94 và 1,414 theo thứ tự tự nhiên. Cả hai thứ tự đều là thứ tự nhất quán với một $G_J$ đồng dạng (cùng các trị riêng), nên các tốc độ như nhau.

::: check chk:cit-young
1. Nếu $\rho_J = 0.6$ với một ma trận sắp thứ tự nhất quán thì $\omega_{\mathrm{opt}}$ và $\rho(G_{\omega_{\mathrm{opt}}})$ bằng bao nhiêu?
2. Ma trận 5 điểm với các điểm theo một thứ tự ngẫu nhiên có tính chất A không? Nó có được sắp thứ tự nhất quán không?
3. $\rho(G_\omega)$ bằng bao nhiêu với $\omega = 1.9$ khi $\rho_J = \cos(\pi/8)$?
:::
