---
title: "Các số thực của L"
source: content/F9-forcing/11-descriptive-determinacy/06-dsdt-reals-of-l.md
source_hash: "4d150f75"
translator: agent
reviewed_by: ""
---

Nếu $\mathbf{V} = \mathbf{L}$, thì các số thực có một thứ tự tốt mà ta viết ra được. Thứ tự này phức tạp đến mức nào? Trong mục này ta đếm các lượng từ của nó. Sau đó ta dùng nó để xây dựng một tập đơn giản mà không đo được. Mục này dùng ZF.

## Một số thực mã hóa một tầng

Hai số thực $x, y \in \mathbf{L}$ xuất hiện ở một tầng $L_\delta$ nào đó, và tầng này biết số nào nhỏ hơn. Tầng này là một tập lớn, nhưng một tầng đếm được thì có thể được mã hóa bằng một số thực.

Cho $\sigma$ là câu trong @thm:cstr-recognition, và cho $\sigma^+$ là hội của $\sigma$ và danh sách hữu hạn các tiên đề trong @prop:gchl-order-absolute, tức là danh sách đi với công thức $\vartheta$ của thứ tự $<_{\mathbf{L}}$. Một số thực $z$ mã hóa một quan hệ trên $\omega$: đặt $m \mathrel{E_z} n$ nếu $z(\langle m, n \rangle) = 1$. Một công thức cố định của lý thuyết tập hợp, khi xét trong cấu trúc $(\omega, E_z)$, chỉ có các lượng từ trên $\omega$. Vậy “$(\omega, E_z) \models \varphi[i, j]$” là một phát biểu số học về $z$.

::: theorem thm:dsdt-l-wellorder (Một thứ tự tốt đơn giản)
1. Tập $\mathcal{N} \cap \mathbf{L}$ là $\Sigma^1_2$. Quan hệ $x <_{\mathbf{L}} y$ trên $\mathcal{N} \cap \mathbf{L}$ là $\Sigma^1_2$.
2. Nếu $\mathbf{V} = \mathbf{L}$, thì $<_{\mathbf{L}}$ là một thứ tự tốt $\Delta^1_2$ của $\mathcal{N}$ có kiểu thứ tự $\omega_1$.
:::

::: proof
1. Ta khẳng định rằng $x <_{\mathbf{L}} y$ khi và chỉ khi có các số thực $z$ và $r$ và các số $i$ và $j$ với những tính chất sau:

   - (a) quan hệ $E_z$ trên $\omega$ bị chặn dưới tốt và có tính ngoại diên, và $\sigma^+$ đúng trong $(\omega, E_z)$;
   - (b) số $r(0)$ là phần tử không có $E_z$-phần tử nào, và với mỗi $k$, các $E_z$-phần tử của $r(k + 1)$ là $r(k)$ và các $E_z$-phần tử của $r(k)$;
   - (c) trong $(\omega, E_z)$, các phần tử $i$ và $j$ là những hàm từ $\omega$ vào $\omega$, và cặp gồm $r(k)$ và $r(l)$ thuộc $i$ khi và chỉ khi $x(k) = l$, và thuộc $j$ khi và chỉ khi $y(k) = l$;
   - (d) ta có $(\omega, E_z) \models \vartheta[i, j]$.

   *Tầng trong phân cấp.* Chỉ có “bị chặn dưới tốt” cần một lượng từ trên các số thực: với mọi $w \in \mathcal{N}$ có một $n$ sao cho $w(n + 1) \mathrel{E_z} w(n)$ là sai. Vậy các điều kiện gộp lại là $\Pi^1_1$, và cùng với lượng từ cho $z$ và $r$ ta được $\Sigma^1_2$. Với $\mathcal{N} \cap \mathbf{L}$, ta bỏ $j$ và (d).

   *Các điều kiện là đủ.* Cho $\pi$ là phép co $(\omega, E_z)$ thành một tập bắc cầu (@thm:tfr-mostowski). Theo @thm:cstr-recognition, tập này là $L_\delta$ với một $\delta$ nào đó. Theo (b) ta có $\pi(r(k)) = k$, và theo (c) ta có $\pi(i) = x$ và $\pi(j) = y$. Vậy $x, y \in L_\delta$, và $\vartheta^{L_\delta}(x, y)$ đúng. Theo @prop:gchl-order-absolute, ta có $x <_{\mathbf{L}} y$.

   *Các điều kiện là cần.* Cho $x <_{\mathbf{L}} y$. Ta làm việc trong $\mathbf{L}$, nơi tiên đề chọn đúng. Cho $\kappa$ là một bản số chính quy không đếm được với $x, y \in L_\kappa$. Theo phần 2 của @prop:cstr-l-kappa, câu $\sigma^+$ đúng trong $L_\kappa$. Cho $X$ là một mô hình con sơ cấp đếm được của $L_\kappa$ chứa $x$, $y$ và mọi phần tử của các bao đóng bắc cầu của chúng. Theo @thm:gchl-condensation, phép co biến $X$ thành một $L_\delta$ nào đó, và nó không làm $x$ và $y$ thay đổi. Tầng $L_\delta$ đếm được và vô hạn. Một song ánh từ $\omega$ lên $L_\delta$ chuyển $\in$ ngược về một quan hệ $E_z$ trên $\omega$. Như vậy ta được $z$, $r$, $i$ và $j$. Với (d), ta dùng @prop:gchl-order-absolute trong $L_\delta$, nơi $\sigma^+$ đúng.

2. Theo @prop:gchl-order-basic, đây là một thứ tự tốt. Vì thứ tự này là tuyến tính, $x <_{\mathbf{L}} y$ sai khi và chỉ khi $x = y$ hoặc $y <_{\mathbf{L}} x$. Vậy phần bù cũng là $\Sigma^1_2$, và quan hệ này là $\Delta^1_2$. Theo chứng minh của phần 1, mỗi số thực $x$ thuộc một tầng đếm được $L_\delta$. Mọi số thực đứng trước $x$ cũng thuộc $L_\delta$, nên chỉ có đếm được số như vậy. Một thứ tự tốt không đếm được mà mọi đoạn đầu đều đếm được thì có kiểu $\omega_1$.
:::

Vì sao điều này không cho $\Sigma^1_1$? Cụm từ “bị chặn dưới tốt” tốn một lượng từ trên các số thực. Nếu bỏ nó, $(\omega, E_z)$ có thể là một tầng giả với một dãy vô hạn giảm các “số thứ tự”, và một cấu trúc như vậy có thể nói những điều sai về các số thực của nó.

## Một tập đơn giản có tính chất xấu

::: proposition prop:dsdt-l-bad-set (Một tập đơn giản không đo được)
Giả sử $\mathbf{V} = \mathbf{L}$. Khi đó có một tập $A \subseteq \mathcal{C}$ thuộc lớp $\Delta^1_2$ mà không đo được và không có tính chất Baire.
:::

::: proof
Với $x \in \mathcal{C}$ và một tập hữu hạn $F \subseteq \omega$, cho $x + F$ là dãy mà ta nhận được từ $x$ khi đổi các bit ở những vị trí thuộc $F$. Hai dãy là *tương đương* nếu chúng chỉ khác nhau ở hữu hạn vị trí, nên lớp của $x$ là $\{x + F : F \subseteq \omega \text{ hữu hạn}\}$. Cho $A$ là tập các phần tử nhỏ nhất theo $<_{\mathbf{L}}$ của các lớp.

*Tầng trong phân cấp.* Cho $F_0, F_1, \dots$ là một danh sách tính được các tập con hữu hạn của $\omega$. Khi đó
$$ x \in A \iff \text{với mọi } m \in \omega : \ \neg \, (x + F_m <_{\mathbf{L}} x) . $$ {#eq:dsdt-bad-set}
Đây là một lượng từ trên các số đứng trước một quan hệ $\Delta^1_2$. Theo @prop:dsdt-closure, tập $A$ là $\Delta^1_2$.

*Các bản sao.* Với $F$ hữu hạn, đặt $A + F = \{x + F : x \in A\}$. Họ đếm được các tập này phủ $\mathcal{C}$, vì mỗi lớp có một phần tử nhỏ nhất. Các tập này đôi một rời nhau: nếu $x + F = x' + F'$ với $x, x' \in A$, thì $x$ và $x'$ tương đương, nên $x = x'$ và $F = F'$.

*Độ đo.* Ánh xạ $x \mapsto x + F$ hoán vị các tập cơ sở $[s]$ của mỗi độ dài đủ lớn. Vậy nó bảo toàn $\mu$. Nếu $A$ đo được, thì mọi tập $A + F$ sẽ có cùng một độ đo $c$, và tổng của các độ đo này sẽ là $1$. Nhưng tổng của vô hạn số cùng bằng $c$ là $0$ hoặc vô hạn.

*Phạm trù.* Giả sử $A$ có tính chất Baire. Nếu $A$ là gầy, thì mọi bản sao đều là gầy, và $\mathcal{C}$ cũng vậy. Vậy $A$ không gầy, và có một $s$ sao cho $[s] \setminus A$ là gầy. Cho $k \ge \operatorname{len}(s)$ và $F = \{k\}$. Ánh xạ $x \mapsto x + F$ ánh xạ $[s]$ lên chính nó. Vậy $[s] \setminus (A + F)$ cũng là gầy. Vì $A$ và $A + F$ rời nhau, $[s]$ là hợp của hai tập gầy này. Điều này mâu thuẫn với @thm:baire-category.
:::

Ta đã biết những tập như vậy từ tiên đề chọn: chọn một điểm từ mỗi lớp. Điều mới là không ai phải chọn, và tập này chỉ ở trên các tập giải tích một tầng.

Vậy @thm:dsdt-baire-property là kết quả tốt nhất có thể trong ZFC. Nếu ZF phi mâu thuẫn, thì ZFC cùng với $\mathbf{V} = \mathbf{L}$ cũng phi mâu thuẫn (@cor:cstr-v-equals-l). Vậy nếu ZF phi mâu thuẫn, thì ZFC không chứng minh được rằng mọi tập $\Delta^1_2$ là đo được, và cũng không chứng minh được rằng mọi tập này có tính chất Baire.

Tính chất tập hoàn hảo đã không còn đúng từ sớm hơn một tầng.

::: proposition prop:dsdt-l-thin-set (Gödel)
Giả sử $\mathbf{V} = \mathbf{L}$. Khi đó có một tập $\Pi^1_1$ không đếm được và không có tập con hoàn hảo nào.
:::

Ý tưởng như sau: một tầng $L_\delta$ mà trong đó mỗi phần tử đều định nghĩa được thì có thể được mã hóa bằng một số thực, cụ thể là bằng tập các câu đúng trong tầng đó. Số thực này là mã *duy nhất* thuộc loại này, nên ta không cần lượng từ nào để chọn một mã. Các mã tạo thành một tập $\Pi^1_1$ không đếm được. Một tập hoàn hảo gồm các mã sẽ làm cho tập $\mathrm{WO}$ trong @prop:dsdt-wo trở thành tập giải tích. @exr:dsdt-coanalytic-thin đưa ra chứng minh theo từng bước.

::: check chk:dsdt-reals-of-l
1. Phần nào trong chứng minh của @thm:dsdt-l-wellorder không còn đúng với một số thực $x \notin \mathbf{L}$?
2. Tập $A$ trong @prop:dsdt-l-bad-set chứa đúng một điểm của mỗi lớp. Tập này có đếm được không?
3. Có một tập hoàn hảo $P \subseteq \mathcal{C}$ mà trong đó không có hai điểm khác nhau nào tương đương hay không? Không dùng $\mathbf{V} = \mathbf{L}$.
4. Cho $M$ là một mô hình bắc cầu đếm được của ZFC và $\mathbf{V} = \mathbf{L}$, và cho $c$ là một số thực Cohen trên $M$. Lấy công thức $\Sigma^1_2$ cho $x <_{\mathbf{L}} y$ trong $M[c]$. Ở đó, công thức này có cho một thứ tự tốt của mọi số thực không?
:::
