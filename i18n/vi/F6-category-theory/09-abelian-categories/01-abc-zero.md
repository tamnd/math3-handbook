---
title: Vật không và cấu xạ không
source: content/F6-category-theory/09-abelian-categories/01-abc-zero.md
source_hash: "2f294454"
translator: agent
reviewed_by: ""
---

Mục này định nghĩa vật không, một vật vừa là vật đầu vừa là vật cuối. Một vật không cho một cấu xạ không giữa hai vật bất kỳ. Các tập có điểm gốc, các nhóm và các môđun có vật không, còn các tập thì không.

## Vật không

Trong $\mathsf{Ab}$, nhóm tầm thường $0$ có đúng một đồng cấu tới mỗi nhóm $A$, đó là ánh xạ $0 \mapsto 0$. Nó cũng có đúng một đồng cấu từ mỗi nhóm $A$, đó là ánh xạ gửi mọi phần tử tới $0$. Vậy $0$ là một [[initial-object|vật đầu]] và một [[terminal-object|vật cuối]] (@def:lim-terminal). Trong $\mathsf{Set}$, hai vai trò này thuộc về hai vật khác nhau: tập rỗng là vật đầu và một tập một điểm là vật cuối.

::: definition def:abc-zero (Vật không và cấu xạ không)
Cho $\mathcal{C}$ là một phạm trù. Một **vật không** của $\mathcal{C}$ là một vật $0$ vừa là vật đầu vừa là vật cuối. Nếu $\mathcal{C}$ có một vật không $0$, thì với các vật $X$ và $Y$, **cấu xạ không** $0_{X, Y} \colon X \to Y$ là hợp thành $X \to 0 \to Y$ của cấu xạ duy nhất $X \to 0$ và cấu xạ duy nhất $0 \to Y$.
:::

::: lean def:abc-zero
:::

Ta viết $0$ thay cho $0_{X, Y}$ khi $X$ và $Y$ đã rõ. Hai vật không $0$ và $0'$ đẳng cấu với nhau qua một đẳng cấu duy nhất $u \colon 0 \to 0'$, vì cả hai đều là vật đầu. Hợp thành $X \to 0' \to Y$ bằng $X \to 0 \xrightarrow{u} 0' \to Y$, vì các cấu xạ đi vào và đi ra từ $0'$ là duy nhất. Đây chính là $X \to 0 \to Y$, nên cấu xạ không không phụ thuộc vào việc chọn vật không. Với các cấu xạ $f \colon Y \to Z$ và $g \colon W \to X$,
$$ f \circ 0_{X, Y} = 0_{X, Z} , \qquad 0_{X, Y} \circ g = 0_{W, Y} . $$
Thật vậy, $f \circ 0_{X, Y}$ là $X \to 0 \to Y \to Z$, và $0 \to Y \to Z$ là cấu xạ duy nhất $0 \to Z$. Đẳng thức thứ hai là đối ngẫu. Vậy hợp thành với một cấu xạ không ở bên nào cũng là một cấu xạ không.

Sau đây là ba ví dụ.

1. *Tập có điểm gốc.* Trong phạm trù $\mathsf{Set}_\ast$ các tập có điểm gốc $(X, x_0)$ và các ánh xạ bảo toàn điểm gốc, một tập một điểm $\{\ast\}$ là một vật không. Một ánh xạ $\{\ast\} \to (X, x_0)$ phải gửi $\ast$ tới $x_0$. Cấu xạ không $(X, x_0) \to (Y, y_0)$ là ánh xạ hằng với giá trị $y_0$.
2. *Môđun.* Trong $\mathsf{Ab}$, trong $\mathsf{Mod}_R$ và trong $\mathsf{Vect}_K$, môđun không $\{0\}$ là một vật không, và cấu xạ không là ánh xạ $x \mapsto 0$. Trong phạm trù $\mathrm{Mat}_K$ các ma trận (@def:cat-matrices), vật $0$ là một vật không, và cấu xạ không $m \to n$ là ma trận không cỡ $n \times m$.
3. *Nhóm.* Trong $\mathsf{Grp}$, nhóm tầm thường $\{e\}$ là một vật không, và cấu xạ không $G \to H$ là đồng cấu tầm thường $g \mapsto e$. Điều tương tự đúng trong phạm trù các vành không có đơn vị. Trong phạm trù các vành có đơn vị, vành không là vật cuối nhưng không là vật đầu, vì $\mathbb{Z}$ là vật đầu.

Các phạm trù $\mathsf{Set}$ và $\mathsf{Top}$ không có vật không. Một vật không $Z$ sẽ là vật đầu, nên $Z$ rỗng, và là vật cuối, nên $Z$ có một điểm. Các tập sắp thứ tự bộ phận cho thêm ví dụ: một tập sắp thứ tự bộ phận có vật không đúng khi nó có một phần tử nhỏ nhất đồng thời là phần tử lớn nhất của nó, tức là khi nó có một phần tử.

## Các cấu xạ triệt tiêu

Cấu xạ không cho phép ta nói rằng một cấu xạ “bằng không” mà không cần đến phần tử. Một đồng cấu nhóm abel $f \colon A \to B$ triệt tiêu trên một nhóm con $K$ đúng khi $f \circ k = 0$ với phép nhúng $k \colon K \to A$. Hạt nhân của $f$ là nhóm con lớn nhất như vậy. @sec:abc-kernels biến điều này thành định nghĩa hạt nhân trong mọi phạm trù có cấu xạ không, và hạt nhân của một ánh xạ giữa các tập có điểm gốc là nghịch ảnh của điểm gốc.

Một phạm trù có thể có các cấu xạ không mà không có vật không. Chỉ cần chọn, với mọi $X$ và $Y$, một cấu xạ $0_{X, Y}$ sao cho hai đẳng thức ở trên được thỏa mãn. Mathlib lấy điều này làm khái niệm cấu xạ không. Trong chương này, mọi phạm trù có cấu xạ không đều có vật không, và các cấu xạ không là các cấu xạ của @def:abc-zero.

::: check chk:abc-zero
1. Trong $\mathsf{Set}_\ast$, mô tả cấu xạ không từ $(\{a, b\}, a)$ tới $(\{c, d\}, d)$.
2. Phạm trù các trường có một vật không hay không?
3. Cho $0$ là một vật không của $\mathcal{C}$. Chứng minh rằng $1_0$ là cấu xạ không $0 \to 0$, và $1_X = 0_{X, X}$ chỉ khi $X$ là một vật không.
:::
