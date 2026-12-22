---
title: Hành trình, đường đi không lặp cạnh, đường đi và chu trình
source: content/D1-discrete-mathematics/10-connectivity/01-walks-trails-paths.md
source_hash: "ef4cc5b0"
translator: agent
reviewed_by: ""
---

Một người lữ hành trong một đồ thị đi từ một đỉnh tới một đỉnh kề, rồi tới một đỉnh kề của đỉnh đó, và cứ thế tiếp tục. Danh sách các đỉnh mà cô ấy đi qua là một hành trình. Mục này đặt tên cho các loại hành trình theo những gì chúng được phép lặp lại, và chỉ ra rằng mỗi hành trình giữa hai đỉnh đều chứa một đường đi giữa hai đỉnh đó.

## Bốn loại hành trình

::: definition def:walk (Hành trình)
Cho $G$ là một đồ thị và $k \ge 0$. Một **hành trình** độ dài $k$ trong $G$ là một danh sách $W = (v_0, v_1, \dots, v_k)$ các đỉnh, trong đó $v_{i-1} v_i$ là một cạnh với mỗi $i = 1, \dots, k$. Đó là một hành trình từ $v_0$ tới $v_k$, và các cạnh $v_{i-1} v_i$ là các bước của nó. Hành trình là [khép kín]{.idx} khi $v_k = v_0$.
:::

::: lean def:walk
:::

Độ dài đếm số bước, không đếm số đỉnh. Một hành trình độ dài 0 là một đỉnh và không có bước nào. Một hành trình có thể dùng một cạnh nhiều lần, và có thể quay ngược lại theo cạnh mà nó vừa dùng.

::: definition def:trail (Đường đi không lặp cạnh)
Một **đường đi không lặp cạnh** là một hành trình không dùng cạnh nào hai lần: các cạnh $v_{i-1} v_i$ với $i = 1, \dots, k$ đôi một khác nhau.
:::

::: lean def:trail
:::

::: definition def:path (Đường đi)
Một **đường đi** là một hành trình mà các đỉnh $v_0, v_1, \dots, v_k$ của nó đôi một khác nhau.
:::

::: lean def:path
:::

::: definition def:cycle (Chu trình)
Một **chu trình** độ dài $k \ge 3$ là một hành trình khép kín $(v_0, v_1, \dots, v_k = v_0)$ trong đó $v_0, \dots, v_{k-1}$ đôi một khác nhau.
:::

::: lean def:cycle
:::

Một đường đi là một đường đi không lặp cạnh: hai bước bằng nhau sẽ cần một đỉnh lặp lại. Một chu trình là một đường đi không lặp cạnh khép kín, vì độ dài của nó ít nhất là 3. @fig:walk-trail-path ở đầu chương cho thấy ba loại này trong cùng một đồ thị.

Các đỉnh và các cạnh của một đường đi độ dài $k$ tạo thành một đồ thị con của $G$ đẳng cấu với đồ thị đường đi $P_{k+1}$ của Chương 9. Tương tự, một chu trình độ dài $k$ cho một đồ thị con đẳng cấu với $C_k$. Vì vậy “một đường đi trong $G$” và “một đồ thị con của $G$ là một đồ thị đường đi” có cùng một nghĩa, và ta dùng cả hai cách nhìn. Một chu trình có thể bắt đầu tại bất kỳ đỉnh nào của nó và đi theo một trong hai chiều: $2k$ danh sách nhận được theo cách này là cùng một chu trình.

Độ dài của một chu trình ít nhất là 3 vì một hành trình khép kín $(u, v, u)$ không phải là một chu trình theo bất kỳ nghĩa hữu ích nào: nó đi theo một cạnh rồi quay lại. Trong một đa đồ thị, hai cạnh giữa $u$ và $v$ tạo thành một chu trình độ dài 2, và một khuyên là một chu trình độ dài 1. Trong chương này các đồ thị là đơn, trừ trong @sec:eulerian-trails.

## Từ hành trình tới đường đi

::: proposition prop:walk-contains-path (Hành trình chứa đường đi)
Nếu một đồ thị có một hành trình từ $u$ tới $v$, thì nó có một đường đi từ $u$ tới $v$ mà các đỉnh và các cạnh đều nằm trong số các đỉnh và các cạnh của hành trình đó. Độ dài của đường đi không vượt quá độ dài của hành trình.
:::

::: proof
Trong tất cả các hành trình từ $u$ tới $v$ chỉ dùng các đỉnh và các cạnh của hành trình đã cho, lấy một hành trình có độ dài nhỏ nhất, $W = (v_0, \dots, v_k)$. Giả sử hai đỉnh của nó bằng nhau, $v_i = v_j$ với $i < j$. Khi đó $(v_0, \dots, v_i, v_{j+1}, \dots, v_k)$ là một hành trình từ $u$ tới $v$ có độ dài $k - (j - i) < k$, vì $v_i = v_j$ kề với $v_{j+1}$. Nó chỉ dùng các đỉnh và các cạnh của $W$. Điều này mâu thuẫn với cách chọn $W$, nên các đỉnh của $W$ đôi một khác nhau, và $W$ là một đường đi.
:::

::: lean prop:walk-contains-path
:::

Chứng minh cắt bỏ phần của hành trình nằm giữa hai lần đi qua cùng một đỉnh. Lặp lại phép cắt cho tới khi không đỉnh nào xuất hiện hai lần. Với hành trình $(1, 2, 5, 2, 3)$ của @fig:walk-trail-path, đỉnh 2 xuất hiện ở vị trí 1 và vị trí 3, và phép cắt cho đường đi $(1, 2, 3)$.

Cùng ý tưởng đó tìm ra các chu trình trong các hành trình khép kín. Một hành trình khép kín có thể không chứa chu trình nào cả, như $(u, v, u)$ cho thấy. Một hành trình khép kín có độ dài lẻ thì khác.

::: proposition prop:conn-odd-closed-walk (Hành trình khép kín lẻ chứa chu trình lẻ)
Mỗi hành trình khép kín có độ dài lẻ đều chứa một chu trình có độ dài lẻ: các đỉnh và các cạnh của chu trình nằm trong số các đỉnh và các cạnh của hành trình.
:::

::: proof
Ta dùng [[strong-induction|quy nạp mạnh]] theo độ dài $k$ của hành trình khép kín $(v_0, \dots, v_k = v_0)$. Độ dài ít nhất là 3, vì một hành trình khép kín độ dài 1 sẽ là một khuyên. Nếu $v_0, \dots, v_{k-1}$ đôi một khác nhau, hành trình là một chu trình có độ dài lẻ. Nếu không, lấy $v_i = v_j$ với $0 \le i < j \le k - 1$. Hành trình tách thành hai hành trình khép kín, $(v_i, v_{i+1}, \dots, v_j)$ có độ dài $j - i$, và $(v_j, \dots, v_k = v_0, v_1, \dots, v_i)$ có độ dài $k - (j - i)$. Hai độ dài này có tổng là số lẻ $k$, nên một trong hai là số lẻ, và nó ngắn hơn $k$ và ít nhất là 1. Theo giả thiết quy nạp, nó chứa một chu trình lẻ.
:::

::: lean prop:conn-odd-closed-walk
:::

::: pitfall pit:conn-walk-length (Độ dài đếm số cạnh)
Một hành trình độ dài $k$ có $k + 1$ phần tử trong danh sách của nó. Đồ thị đường đi $P_n$ có $n$ đỉnh và độ dài $n - 1$. Khi bạn đếm số bước của một đường đi, đừng đếm số đỉnh của nó.
:::

::: check chk:conn-walks
1. Trong đồ thị của @fig:walk-trail-path, $(1, 2, 3, 4, 5, 6, 1)$ có phải là một chu trình không? $(2, 3, 4, 5, 2, 1)$ là một đường đi không lặp cạnh, một đường đi, hay không phải cả hai?
2. Rút gọn hành trình $(6, 5, 2, 1, 6, 5, 4)$ thành một đường đi bằng phép cắt của @prop:walk-contains-path.
3. Cho một hành trình khép kín có độ dài chẵn trong $K_3$ không phải là một chu trình nhưng chứa một chu trình.
:::
