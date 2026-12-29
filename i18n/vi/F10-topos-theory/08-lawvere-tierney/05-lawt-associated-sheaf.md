---
title: "Bó liên kết"
source: content/F10-topos-theory/08-lawvere-tierney/05-lawt-associated-sheaf.md
source_hash: "837302b4"
translator: agent
reviewed_by: ""
---

Chương 3 đã dựng bó của một tiền bó bằng phép dựng cộng, hai lần. Phép dựng đó dùng các sàng phủ của một site. Ở đây ta dựng bó đối với một toán tử $j$ trên một topos $\mathcal{E}$ bất kỳ, qua ba bước mà @fig:lawt-associated cho thấy. Trước hết, chia $X$ cho bao đóng của đường chéo của nó. Sau đó, nhúng thương vào một bó. Cuối cùng, lấy bao đóng ở đó.

::: figure fig:lawt-associated {fig=f10-lawt-associated width=0.9}
Ba bước cho đồ thị $G$ có các đỉnh $u, v$ và các cạnh $u \to v$, $u \to v$, $v \to v$, và toán tử $\neg\neg$ trên các đồ thị. Trái: $G$. Giữa: thương $I$ theo đường chéo đóng, trong đó hai cạnh song song trở thành một. Phải: bao đóng $\mathbf{a} G$ trong một bó, đồ thị đầy đủ trên hai đỉnh với bốn cạnh. Chương trình tính thương và bó, và nó kiểm tra các kích thước $(2, 3)$, $(2, 2)$ và $(2, 4)$.
:::

Hai sự kiện về các ảnh trong một topos được dùng dưới đây. Cho $f = m e$ với $e$ là một toàn cấu và $m \colon A \rightarrowtail Y$ là một đơn cấu. Nếu $f$ phân tích qua một vật con $B$ của $Y$, thì $e$ phân tích qua $m^{-1}(B)$, nên $m^{-1}(B) \rightarrowtail A$ là một toàn cấu và một đơn cấu, và là một đẳng cấu, vì một topos là cân bằng (@prop:etop-balanced). Vậy $A \le B$, và $m$ là ảnh của $f$ (@thm:etop-image). Thứ hai, các ảnh bảo toàn tính trù mật. Cho $e \colon X \to Z$, và cho $A \le B$ trong $\operatorname{Sub}(X)$ với $A$ trù mật trong $B$. Viết $e(B)$ cho ảnh của $B \rightarrowtail X \to Z$. Khi đó $B \le \overline{A} \le \overline{e^{-1}(e(A))} = e^{-1}(\overline{e(A)})$, nên $e(B) \le \overline{e(A)}$, và $e(A)$ trù mật trong $e(B)$.

## Phép dựng

Cho $\overline{\Delta}_X$ là bao đóng của đường chéo $\Delta_X \colon X \rightarrowtail X \times X$. Nó là đóng, nên ánh xạ phân loại của nó phân tích qua $\Omega_j$ (@prop:lawt-closed-classifier) thành $\delta \colon X \times X \to \Omega_j$. Cho $\sigma_X \colon X \to \Omega_j^X$ là chuyển vị của $\delta$. Cho $\sigma_X = i e$ với $e \colon X \to I_X$ là một toàn cấu và $i$ là một đơn cấu. Cho $\mathbf{a} X$ là bao đóng của $I_X$ trong $\Omega_j^X$, và cho $\eta_X \colon X \to \mathbf{a} X$ là $e$ tiếp theo là $I_X \rightarrowtail \mathbf{a} X$.

::: theorem thm:lawt-associated-sheaf (Bó liên kết) {lean="none: chương này không có liên kết với Lean"}
Cho $j$ là một toán tử trên một topos $\mathcal{E}$, và cho $X$ là một vật.

1. $\overline{\Delta}_X$ là một quan hệ tương đương, và nó là cặp hạt nhân của $\eta_X$. Vật $\mathbf{a} X$ là một $j$-bó, và $I_X$ trù mật trong nó.
2. Với mỗi $j$-bó $F$ và mỗi ánh xạ $\varphi \colon X \to F$, có đúng một ánh xạ $\psi \colon \mathbf{a} X \to F$ với $\psi \eta_X = \varphi$. Vậy $\mathbf{a}$ là một hàm tử và là một liên hợp trái của phép bao hàm $\mathsf{Sh}_j(\mathcal{E}) \to \mathcal{E}$, và $\eta_F$ là một đẳng cấu với mỗi bó $F$.
3. $\mathbf{a}$ bảo toàn các giới hạn hữu hạn.
:::

::: proof
Ta viết $(x, y) \in R$ khi một ánh xạ $(x, y) \colon T \to X \times X$ phân tích qua $R$. Các vật con có cùng các ánh xạ như vậy thì bằng nhau.

*Một quan hệ tương đương.* $\Delta_X \le \overline{\Delta}_X$ cho tính phản xạ. Phép đổi chỗ $\tau$ của $X \times X$ có $\tau^{-1}(\Delta_X) = \Delta_X$, nên $\tau^{-1}(\overline{\Delta}_X) = \overline{\Delta}_X$ theo tính ổn định, và đây là tính đối xứng. Trong $X^3$, cho $D_{kl} = \pi_{kl}^{-1}(\Delta_X)$ với các phép chiếu $\pi_{kl}$ vào $X \times X$. Khi đó $D_{12} \wedge D_{23} \le D_{13}$, và theo tính ổn định
$$ \pi_{12}^{-1} (\overline{\Delta}_X) \wedge \pi_{23}^{-1} (\overline{\Delta}_X) = \overline{D_{12} \wedge D_{23}} \le \overline{D_{13}} = \pi_{13}^{-1} (\overline{\Delta}_X) , $$
và đây là tính bắc cầu.

*Cặp hạt nhân.* Với $x \colon T \to X$, chuyển vị của $\sigma_X x$ là $\delta (x \times 1)$, ánh xạ này phân loại $R_x = (x \times 1)^{-1} (\overline{\Delta}_X)$ trong $T \times X$. Vậy $\sigma_X x = \sigma_X y$ khi và chỉ khi $R_x = R_y$, theo phần 2 của @prop:lawt-closed-classifier. Nếu $(x, y) \in \overline{\Delta}_X$, thì với $(t, z) \colon U \to T \times X$ ta có $(x t, y t) \in \overline{\Delta}_X$, nên $(x t, z) \in \overline{\Delta}_X$ khi và chỉ khi $(y t, z) \in \overline{\Delta}_X$. Do đó $R_x = R_y$. Ngược lại, $(1_T, y) \in R_y$ vì $(y, y) \in \overline{\Delta}_X$, nên $R_x = R_y$ cho $(x, y) \in \overline{\Delta}_X$. Vậy $\overline{\Delta}_X$ là cặp hạt nhân của $\sigma_X$, và do đó cũng là cặp hạt nhân của $e$ và của $\eta_X$, hai ánh xạ chỉ khác $\sigma_X$ ở các đơn cấu.

*Một bó.* $\Omega_j$ là một bó, nên $\Omega_j^X$ là một bó (@prop:lawt-sheaf-facts). Vật con đóng $\mathbf{a} X$ là một bó theo cùng mệnh đề đó. Bao đóng của $I_X$ trong $\mathbf{a} X$ là $\mathbf{a} X \wedge \overline{I_X} = \mathbf{a} X$, nên $I_X$ trù mật trong $\mathbf{a} X$.

*Tính chất phổ dụng.* Cho $F$ là một bó và $\varphi \colon X \to F$. Hai ánh xạ $\varphi \pi_1, \varphi \pi_2 \colon \overline{\Delta}_X \to F$ trùng nhau trên $\Delta_X$, vật con trù mật trong $\overline{\Delta}_X$. Vậy chúng bằng nhau. Mỗi toàn cấu trong một topos là bộ đối cân bằng của cặp hạt nhân của nó (@prop:etop-exactness). Vậy $\varphi = \varphi' e$ với đúng một $\varphi' \colon I_X \to F$. Vì $I_X$ trù mật trong $\mathbf{a} X$, ánh xạ $\varphi'$ mở rộng được theo đúng một cách thành $\psi \colon \mathbf{a} X \to F$. Nếu cũng có $\psi' \eta_X = \varphi$, thì $\psi'$ và $\psi$ trùng nhau trên $I_X$, vì $e$ là một toàn cấu, và do đó $\psi' = \psi$. Tính chất phổ dụng này làm cho $\mathbf{a}$ là một hàm tử và là một liên hợp trái của phép bao hàm, với đơn vị $\eta$.

*Một phép thử cho $\mathbf{a}$.* Cho $F$ là một bó, và cho $g \colon X \to F$ có cặp hạt nhân $\overline{\Delta}_X$ và một ảnh trù mật $g = m' e'$. Ta khẳng định rằng ánh xạ $\psi \colon \mathbf{a} X \to F$ với $\psi \eta_X = g$ là một đẳng cấu. Các toàn cấu $e$ và $e'$ có cùng cặp hạt nhân, và mỗi toàn cấu là bộ đối cân bằng của cặp đó, nên $e' = \theta e$ với một đẳng cấu $\theta$. Ánh xạ $m' \theta \colon I_X \to F$ mở rộng thành $\mathbf{a} X \to F$, và ánh xạ này là $\psi$ theo tính duy nhất. Ánh xạ $\theta^{-1}$, tiếp theo là $I_X \rightarrowtail \mathbf{a} X$, mở rộng từ ảnh trù mật của $g$ thành $\psi' \colon F \to \mathbf{a} X$. Khi đó $\psi' \psi$ là ánh xạ đồng nhất trên vật con trù mật $I_X$, và $\mathbf{a} X$ là tách, nên $\psi' \psi = 1$. Tương tự, $\psi \psi' = 1$.

Với một bó $F$, ánh xạ đồng nhất $g = 1_F$ có cặp hạt nhân $\Delta_F = \overline{\Delta}_F$ (@prop:lawt-separated) và ảnh $F$. Vậy $\eta_F$ là một đẳng cấu.

*Các giới hạn hữu hạn.* Vật $1$ là một bó, nên $\mathbf{a} 1 \cong 1$. Cho $X$ và $Y$ là các vật, và cho $g = \eta_X \times \eta_Y$, một ánh xạ vào bó $\mathbf{a} X \times \mathbf{a} Y$. Đọc $(X \times Y)^2$ như $X^2 \times Y^2$ với các phép chiếu $p$ và $q$. Khi đó $\Delta_{X \times Y} = p^{-1}(\Delta_X) \wedge q^{-1}(\Delta_Y)$, và theo tính ổn định, bao đóng của nó là $p^{-1}(\overline{\Delta}_X) \wedge q^{-1}(\overline{\Delta}_Y)$, cặp hạt nhân của $g$. Ánh xạ $e_X \times e_Y = (e_X \times 1)(1 \times e_Y)$ là một toàn cấu, vì các kéo lùi của các toàn cấu là các toàn cấu (@lem:etop-epi-stable). Vậy ảnh của $g$ là $I_X \times I_Y$, và theo tính ổn định, bao đóng của nó là $\overline{I_X} \times \overline{I_Y} = \mathbf{a} X \times \mathbf{a} Y$. Phép thử cho một đẳng cấu $\psi \colon \mathbf{a}(X \times Y) \to \mathbf{a} X \times \mathbf{a} Y$ với $\psi \eta_{X \times Y} = \eta_X \times \eta_Y$. Ánh xạ $(\mathbf{a} \pi_1, \mathbf{a} \pi_2)$ cũng có tính chất này, nên theo phần 2 nó là $\psi$.

Cho $E \rightarrowtail X$ là bộ cân bằng của $u, v \colon X \to Y$, và cho $E' \rightarrowtail \mathbf{a} X$ là bộ cân bằng của $\mathbf{a} u$ và $\mathbf{a} v$, một bó. Vì $\mathbf{a} u \, \eta_X = \eta_Y u$, ánh xạ $\eta_X$ hạn chế thành $g \colon E \to E'$. Cặp hạt nhân của nó là $\overline{\Delta}_X \wedge (E \times E)$. Đây là bao đóng của $\Delta_E = \Delta_X \wedge (E \times E)$ trong $E \times E$, vì $(E \times E) \wedge \overline{\Delta_X \wedge (E \times E)} = (E \times E) \wedge \overline{\Delta}_X$. Tiếp theo, $\eta_X^{-1}(E')$ là bộ cân bằng của $\eta_Y u$ và $\eta_Y v$, tức là $(u, v)^{-1} (\overline{\Delta}_Y) = \overline{E}$. Vì $\eta_X$ là $e$ tiếp theo là một đơn cấu, ta có $e^{-1}(I_X \wedge E') = \overline{E}$, và $I_X \wedge E' = e(\overline{E})$, vì $e$ ánh xạ kéo lùi lên $I_X \wedge E'$ (@lem:etop-epi-stable). Các ảnh bảo toàn tính trù mật, nên $e(E)$ trù mật trong $I_X \wedge E'$. Và $I_X \wedge E'$ trù mật trong $E'$, vì $\overline{I_X \wedge E'} = \mathbf{a} X \wedge \overline{E'} \ge E'$. Vậy ảnh $e(E)$ của $g$ trù mật trong $E'$, và phép thử cho một đẳng cấu $\mathbf{a} E \cong E'$. Hợp thành của nó với $E' \rightarrowtail \mathbf{a} X$ là ảnh qua $\mathbf{a}$ của đơn cấu $E \rightarrowtail X$, cũng theo phần 2. Một hàm tử bảo toàn $1$, các tích hai thừa số và các bộ cân bằng thì bảo toàn các giới hạn hữu hạn.
:::

Bước thứ nhất tự nó đã có ích. Vật $I_X$ là tách, vì nó là một vật con của một bó, và mỗi ánh xạ từ $X$ đến một vật tách phân tích qua nó. Vậy $X \to I_X$ là thương tách tốt nhất của $X$.

## Hai phép dựng đặt cạnh nhau

Với các tiền bó, với $J = J_j$, đường chéo đóng dễ tính. Theo @thm:lawt-grothendieck, $(x, y) \in \overline{\Delta}_P(c)$ khi và chỉ khi sàng $\{ f : x \cdot f = y \cdot f \}$ phủ $c$. Theo @lem:shfs-plus-presheaf, điều này xảy ra khi và chỉ khi $x$ và $y$ có cùng ảnh trong $P^+(c)$. Vậy $I_P$ là ảnh của $P \to P^+$. Cả $\mathbf{a} P$ và $P^{++}$ đều có tính chất phổ dụng của phần 2 (@thm:shfs-sheafification, @prop:lawt-sheaves-presheaves), nên chúng đẳng cấu với nhau.

::: example ex:lawt-associated-two (Hai phép dựng trên hai ví dụ)
Lấy đồ thị $G$ của @ex:shfs-graphs, có các đỉnh $u, v$ và các cạnh $u \to v$, $u \to v$, $v \to v$, và toán tử $\neg\neg$, có tôpô sinh bởi $\{s, t\}$. Hai cạnh $u \to v$ có cùng các đầu, nên sàng mà trên đó chúng trùng nhau là $st$, sàng này phủ. Chúng trở thành một cạnh trong $I_G$, đồ thị có $2$ đỉnh và $2$ cạnh. Bao đóng thêm vào các cạnh $v \to u$ và $u \to u$, nên $\mathbf{a} G$ có $2$ đỉnh và $4$ cạnh. Phép dựng cộng đến đó trong một bước: $G^+$ đã có $4$ cạnh, và $G^{++} = G^+$.

Bây giờ lấy không gian rời rạc $\{p, q\}$ và tiền bó $P$ có hai phần tử trên mỗi tập mở và các phép hạn chế là ánh xạ đồng nhất, như trong @ex:shfs-two-points. Trên các tập mở $\varnothing, \{p\}, \{q\}, \{p, q\}$, phép dựng cộng cho các kích thước $(1, 2, 2, 2)$ rồi $(1, 2, 2, 4)$. Ở đây bước thứ nhất cho $I_P$ với các kích thước $(1, 2, 2, 2)$: trên $\varnothing$ sàng rỗng phủ, nên mọi phần tử trở thành một. Bao đóng cho $(1, 2, 2, 4)$. Ở đây cả hai phương pháp đều cần hai bước.
:::

Chương trình tính bước thứ nhất như thương của mỗi $P(c)$ theo đường chéo đóng, và bước thứ hai như phép dựng cộng của thương tách. Phép lấy thương như sau.

```go file=examples/F10/operators/presheaf.go region=quotient
// Quotient returns the first step of the associated sheaf: P divided by the
// closure of its diagonal. The pair (x, y) lies in the closure at c when
// j_c sends the sieve of the arrows f with x·f = y·f to the maximal sieve.
// The second result maps each element to its class.
func (C *Cat) Quotient(j Op, P Presheaf) (Presheaf, [][]int) {
    cls := make([][]int, C.Objects)
    rep := make([][]int, C.Objects)
    for c := range cls {
        cls[c] = make([]int, P.Size[c])
        for x := range cls[c] {
            cls[c][x] = -1
            for k, y := range rep[c] {
                if C.closeDiag(j, P, c, x, y) {
                    cls[c][x] = k
                    break
                }
            }
            if cls[c][x] < 0 {
                cls[c][x] = len(rep[c])
                rep[c] = append(rep[c], x)
            }
        }
    }
    Q := Presheaf{Size: make([]int, C.Objects), Act: make([][]int, C.Arrows())}
    for c := range rep {
        Q.Size[c] = len(rep[c])
    }
    for f := range C.Dom {
        for _, x := range rep[C.Cod[f]] {
            Q.Act[f] = append(Q.Act[f], cls[C.Dom[f]][P.Act[f][x]])
        }
    }
    return Q, cls
}
```

Các phép thử kiểm tra, với cả bốn toán tử trên đồ thị, rằng thương là tách, rằng bước thứ hai là một bó, và rằng các kích thước của nó trùng với các kích thước của $G^{++}$.

::: check chk:lawt-associated
Với đồ thị $G$ ở trên và toán tử $v \vee {-}$, hãy tính $I_G$ và $\mathbf{a} G$. Dùng bảng của @ex:lawt-graph-operators để quyết định khi nào hai đỉnh hay hai cạnh trở thành bằng nhau.
:::
