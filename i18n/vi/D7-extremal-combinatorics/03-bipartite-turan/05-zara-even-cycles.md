---
title: "Chu trình chẵn"
source: content/D7-extremal-combinatorics/03-bipartite-turan/05-zara-even-cycles.md
source_hash: "1986ce67"
translator: agent
reviewed_by: ""
---

Để buộc có một chu trình lẻ, ta cần nhiều hơn $\lfloor n^2/4 \rfloor$ cạnh, vì một đồ thị hai phía đầy đủ không có chu trình lẻ nào. Với một chu trình chẵn $C_{2k}$, cấp nhỏ hơn nhiều. Cận của mục này có số mũ $1 + 1/k$, và số mũ này dần đến 1 khi $k$ tăng.

Với một đồ thị có các bậc lớn và *không có bất kỳ* chu trình nào có độ dài không quá $2k$, việc tìm một cận là dễ. Từ một đỉnh ta có thể đi $k$ bước, và mọi hành trình không quay ngược lại đều kết thúc ở các đỉnh khác nhau. Vậy số đỉnh mà ta đến được vào khoảng $\delta^k$, trong đó $\delta$ là bậc nhỏ nhất. Nếu chỉ cấm $C_{2k}$ thì các chu trình ngắn hơn có thể đưa các hành trình gặp lại nhau. Ta cần một công cụ biến một đám các chu trình ngắn thành một chu trình có độ dài $2k$.

## Đường đi giữa hai phần của một chu trình

Cho $F$ là một chu trình thêm một *dây cung*, tức là thêm một cạnh nối hai đỉnh không kề nhau trên chu trình. Tô các đỉnh của nó bằng hai màu. Một đường đi bắt đầu ở một màu và kết thúc ở màu kia có thể có những độ dài nào? @fig:zara-chord cho thấy một ví dụ trong đó mọi độ dài đều xuất hiện.

::: figure fig:zara-chord {fig=d7-zara-chord width=1}
Một chu trình có 6 đỉnh và một dây cung. Các đỉnh tô đặc là phần $A$, các đỉnh rỗng là phần $B$. Năm khung cho thấy các đường đi có độ dài từ 1 đến 5 với một đầu mút trong $A$ và một đầu mút trong $B$. Các màu xen kẽ nhau trên chu trình, nên các đường đi có độ dài 2 và 4 cần đến dây cung.
:::

::: lemma lem:zara-ab-paths (Đường đi giữa hai phần)
Cho $F$ là một chu trình thêm một dây cung, có $v(F)$ đỉnh. Cho $V(F) = A \cup B$ với $A$ và $B$ rời nhau và khác rỗng. Giả sử $F$ không phải là đồ thị hai phía với hai phía $A$ và $B$. Khi đó với mỗi độ dài $\ell$ mà $1 \le \ell \le v(F) - 1$, trong $F$ có một đường đi có độ dài $\ell$ với một đầu mút trong $A$ và đầu mút kia trong $B$.
:::

Ta phải loại trừ trường hợp này: trong một đồ thị hai phía, một đường đi có độ dài chẵn có cả hai đầu mút trong cùng một phía. Để chứng minh, ta giả sử rằng thiếu một độ dài $\ell$. Khi đó các đường đi trên chu trình cho thấy cách tô màu là tuần hoàn. Các đường đi qua dây cung cho thấy chu kỳ bằng 2, và khi đó $F$ là đồ thị hai phía với hai phía $A$ và $B$.

::: proof
Đặt $N = v(F)$, và gọi chu trình là $v_0 v_1 \dots v_{N-1}$, với các chỉ số modulo $N$. Gọi dây cung là $v_0 v_r$. Ta có thể giả sử $2 \le r \le N/2$, vì ta có thể đi quanh chu trình theo chiều ngược lại và bắt đầu ở đầu kia của dây cung. Viết $\chi(i)$ cho màu của $v_i$, là $A$ hoặc $B$. Giả sử không có đường đi nào có độ dài $\ell$ với hai đầu mút khác màu.

*Chu kỳ.* Đường đi $v_i v_{i+1} \dots v_{i + \ell}$ có độ dài $\ell \le N - 1$. Vậy $\chi(i + \ell) = \chi(i)$ với mọi $i$. Gọi $m \ge 1$ là số nhỏ nhất với $\chi(i + m) = \chi(i)$ với mọi $i$. Tập tất cả các chu kỳ đóng với phép cộng và phép trừ, và chứa $\ell$ và $N$. Vậy $m$ là ước của $\ell$ và $N$, và là ước của mọi chu kỳ khác. Vì cả hai màu đều xuất hiện, $m \ge 2$. Khi đó một mệnh đề về $\chi(i)$ đúng với $m$ số $i$ liên tiếp thì đúng với mọi $i$. Ta chỉ ra rằng $m = 2$ và $r$ là số lẻ. Khi đó các màu xen kẽ nhau trên chu trình và hai đầu mút của dây cung khác màu. Vậy $F$ là đồ thị hai phía với hai phía $A$ và $B$, trái với giả thiết.

*Bốn loại đường đi qua dây cung.* Một đường đi có độ dài $\ell$ dùng dây cung có $j$ cạnh trước dây cung và $\ell - 1 - j$ cạnh sau nó, với một $j$ nào đó mà $0 \le j \le \ell - 1$. Ở mỗi đầu của dây cung, đường đi có thể đi tiếp theo hai hướng. Chẳng hạn, đường đi $v_{-j} \dots v_{-1} v_0 v_r v_{r+1} \dots v_{r + \ell - 1 - j}$ thuộc kiểu này. Nó là một đường đi nếu hai đoạn của nó không gặp nhau. Hai đầu mút có cùng màu, và ta có thể bỏ $\ell$ khỏi một chỉ số vì $m$ là ước của $\ell$. Điều này cho

1. đẳng thức $\chi(-j) = \chi(r - 1 - j)$, nếu $\ell \le N - r$;
2. đẳng thức $\chi(j) = \chi(r + 1 + j)$, nếu $\ell \le r$;
3. đẳng thức $\chi(-j) = \chi(r + 1 + j)$, nếu $j \le N - r - 1$ và $\ell - 1 - j \le r - 1$;
4. đẳng thức $\chi(j) = \chi(r - 1 - j)$, nếu $j \le r - 1$ và $\ell - 1 - j \le N - r - 1$.

Trong các loại 1 và 2, cả hai đoạn nằm ở cùng một bên của dây cung. Trong các loại 3 và 4, chúng nằm ở hai bên khác nhau.

*Trường hợp $\ell \le r$.* Vì $r \le N - r$, các loại 1 và 2 đúng với $\ell \ge m$ số $j = 0, \dots, \ell - 1$. Vậy $r - 1$ và $r + 1$ là các chu kỳ. Do đó $m$ là ước của $(r + 1) - (r - 1) = 2$. Vậy $m = 2$, và $r - 1$ là số chẵn.

*Trường hợp $\ell > r$.* Loại 3 đúng với các $j$ mà $\ell - r \le j \le \min(\ell - 1, N - r - 1)$. Loại 4 đúng với các $j$ mà $\max(0, \ell - N + r) \le j \le r - 1$. Mỗi khoảng này có $\min(r, N - \ell)$ số. Ta khẳng định rằng số này ít nhất bằng $m$. Số $N - \ell$ là số dương và chia hết cho $m$, nên $N - \ell \ge m$. Nếu $r < N - \ell$ thì $\ell < N - r$, và loại 1 đúng với $j = 0, \dots, \ell - 1$. Vậy $r - 1$ là một bội dương của $m$, và $r > m$. Điều này chứng minh khẳng định. Vậy các đẳng thức của các loại 3 và 4 đúng với mọi số nguyên $j$. Ta thay $j$ bằng $-j$ trong loại 4 và được $\chi(-j) = \chi(r - 1 + j)$. Cùng với loại 3, điều này cho $\chi(r + 1 + j) = \chi(r - 1 + j)$ với mọi $j$. Vậy 2 là một chu kỳ, và $m = 2$. Loại 4 với $j = 0$ cho $\chi(0) = \chi(r - 1)$, nên $r - 1$ là số chẵn.
:::

Một chương trình có thể kiểm tra bổ đề với mọi cách tô màu của các chu trình nhỏ, và các phép thử của chương này làm điều đó đến $v(F) = 9$.

## Định lý

::: theorem thm:zara-bondy-simonovits (Bondy và Simonovits)
Cho $k \ge 2$ và $n \ge 1$. Mọi đồ thị trên $n$ đỉnh không chứa $C_{2k}$ có ít hơn $8k \, n^{1 + 1/k}$ cạnh.
:::

Kế hoạch của chứng minh như sau. Ta chuyển sang một đồ thị con hai phía trong đó mọi bậc đều lớn. Từ một đỉnh, ta xét các tầng của một phép [[breadth-first-search|tìm kiếm theo chiều rộng]]. @lem:zara-ab-paths cho thấy có ít cạnh giữa hai tầng liên tiếp. Khi đó mỗi tầng phải lớn hơn nhiều so với tầng trước, và sau $k$ bước có nhiều hơn $n$ đỉnh. Trước hết ta cần hai sự kiện về các đồ thị có nhiều cạnh.

::: lemma lem:zara-dense (Đồ thị con dày)
1. Cho $a > 0$ là một số thực. Một đồ thị có $n \ge 1$ đỉnh và ít nhất $an$ cạnh có một đồ thị con khác rỗng trong đó mọi bậc đều lớn hơn $a$.
2. Cho $k \ge 2$. Một đồ thị hai phía có $N \ge 1$ đỉnh và ít nhất $kN$ cạnh chứa một chu trình có dây cung với ít nhất $2k$ đỉnh.
:::

::: proof
1. Chừng nào còn một đỉnh có bậc không quá $a$, hãy xóa đỉnh đó. Mỗi bước xóa một đỉnh và không quá $a$ cạnh, nên số cạnh luôn ít nhất bằng $a$ lần số đỉnh. Khi chỉ còn một đỉnh, điều này sẽ cho $0 \ge a$, và điều này sai. Vậy quá trình dừng lại trước đó, và khi ấy mọi bậc đều lớn hơn $a$.
2. Theo phần 1, có một đồ thị con trong đó mọi bậc ít nhất là $k + 1$. Gọi $v_0 v_1 \dots v_M$ là một đường đi dài nhất trong đồ thị con này. Mọi đỉnh kề của $v_0$ nằm trên đường đi, vì nếu không thì có một đường đi dài hơn. Đồ thị là đồ thị hai phía, nên các đỉnh kề đó là các đỉnh $v_i$ với $i$ lẻ. Có ít nhất $k + 1$ đỉnh như vậy, nên đỉnh cuối cùng là $v_i$ với $i \ge 2k + 1$. Chu trình $v_0 v_1 \dots v_i$ có ít nhất $2k + 2$ đỉnh. Có một đỉnh kề khác $v_h$ của $v_0$ với $1 < h < i$ vì $k + 1 \ge 3$, và $v_0 v_h$ là một dây cung.
:::

::: proof (Chứng minh của @thm:zara-bondy-simonovits)
Cho $G$ là một đồ thị có $n$ đỉnh và ít nhất $8k \, n^{1 + 1/k}$ cạnh. Ta chỉ ra rằng $G$ chứa $C_{2k}$.

*Chuẩn bị.* Mọi đồ thị có một đồ thị con hai phía chứa ít nhất một nửa số cạnh của nó. Để thấy điều này, lần lượt đặt từng đỉnh vào phía mà ở đó nó có ít đỉnh kề đã được đặt trước hơn. Vậy $G$ có một đồ thị con hai phía có $n$ đỉnh và ít nhất $4k \, n^{1/k} \cdot n$ cạnh. Theo phần 1 của @lem:zara-dense, đồ thị này chứa một đồ thị con khác rỗng $G'$ trong đó mọi bậc đều lớn hơn $\delta = 4k \, n^{1/k}$. Giả sử $G'$ không chứa $C_{2k}$. Chọn một đỉnh $x$ của $G'$, và gọi $V_i$ là tập các đỉnh ở khoảng cách $i$ đến $x$ trong $G'$. Vì $G'$ là đồ thị hai phía, mỗi cạnh có đầu mút trong $V_i$ đi đến $V_{i-1}$ hoặc $V_{i+1}$.

*Khẳng định: nếu $1 \le i \le k - 1$ và $V_i$ khác rỗng thì có ít hơn $k (\lvert V_i \rvert + \lvert V_{i+1} \rvert)$ cạnh giữa $V_i$ và $V_{i+1}$.* Giả sử không phải vậy. Theo phần 2 của @lem:zara-dense, đồ thị giữa $V_i$ và $V_{i+1}$ chứa một chu trình có dây cung $F$ với $v(F) \ge 2k$. Đặt $Y = V(F) \cap V_i$. Khi đó $\lvert Y \rvert \ge k \ge 2$. Cho $T$ là một cây của phép tìm kiếm theo chiều rộng từ $x$, vậy mỗi đỉnh của một tầng $V_j$ với $j \ge 1$ có đỉnh cha trong $V_{j-1}$. Gọi $y$ là đỉnh của $T$ có khoảng cách đến $x$ lớn nhất sao cho mọi đỉnh của $Y$ đều là hậu duệ của $y$. Vì $\lvert Y \rvert \ge 2$, đỉnh $y$ nằm trong một tầng $V_j$ với $j < i$. Theo cách chọn $y$, mỗi đỉnh của $Y$ là một đỉnh con của $y$ hoặc là hậu duệ của một đỉnh con như vậy, và có ít nhất hai đỉnh con khác nhau xuất hiện. Gọi $z$ là một trong các đỉnh con này, gọi $A$ là tập các đỉnh của $Y$ bằng $z$ hoặc là hậu duệ của $z$, và đặt $B = V(F) \setminus A$ (@fig:zara-levels (a)).

Khi đó $A$ và $B$ khác rỗng. Đồ thị $F$ là đồ thị hai phía liên thông, và cặp hai phía duy nhất của nó là $Y$ và $V(F) \setminus Y$. Vì $A$ là một tập con thực sự khác rỗng của $Y$, hai phần $A$ và $B$ không phải là hai phía này. Đặt $\ell = 2k - 2(i - j)$. Từ $1 \le i - j \le i \le k - 1$ ta được $2 \le \ell \le 2k - 2 \le v(F) - 1$. Theo @lem:zara-ab-paths, $F$ có một đường đi $P$ có độ dài $\ell$ với một đầu mút $a \in A$ và một đầu mút $b \in B$. Số $\ell$ là số chẵn, nên cả hai đầu mút nằm trong cùng một phía của $F$. Vì $a \in Y$, ta có $b \in Y \setminus A$. Đường đi trong $T$ từ $a$ lên $y$ đi qua $z$, còn đường đi từ $b$ lên $y$ thì không. Cả hai có độ dài $i - j$, và chúng chỉ gặp nhau tại $y$. Mọi đỉnh của chúng trừ $a$ và $b$ nằm trong các tầng trước $V_i$, nên không nằm trên $P$. Cùng với $P$, chúng tạo thành một chu trình có độ dài $\ell + 2(i - j) = 2k$. Đây là một mâu thuẫn, và khẳng định được chứng minh.

*Các tầng tăng lên.* Ta chỉ ra bằng quy nạp rằng với $0 \le i \le k - 1$, ta có
$$ \lvert V_{i+1} \rvert > n^{1/k} \, \lvert V_i \rvert . $$ {#eq:zara-growth}
Với $i = 0$ điều này đúng, vì $\lvert V_1 \rvert$ là bậc của $x$, và bậc này lớn hơn $4k \, n^{1/k}$. Cho $1 \le i \le k - 1$ và giả sử @eq:zara-growth đúng với $i - 1$. Khi đó $\lvert V_{i-1} \rvert \le \lvert V_i \rvert$, và $V_i$ khác rỗng. Các cạnh có đầu mút trong $V_i$ đi đến $V_{i-1}$ hoặc $V_{i+1}$. Có không quá $k (\lvert V_{i-1} \rvert + \lvert V_i \rvert)$ cạnh giữa $V_{i-1}$ và $V_i$: với $i \ge 2$ đây là khẳng định trên, và với $i = 1$ có $\lvert V_1 \rvert$ cạnh. Vậy
$$ \delta \, \lvert V_i \rvert \le k \left( \lvert V_{i-1} \rvert + \lvert V_i \rvert \right) + k \left( \lvert V_i \rvert + \lvert V_{i+1} \rvert \right) \le 3k \, \lvert V_i \rvert + k \, \lvert V_{i+1} \rvert , $$
và bất đẳng thức thứ nhất là ngặt theo khẳng định trên, áp dụng cho $i$. Ta chia cho $k$ và được $\lvert V_{i+1} \rvert > (4 n^{1/k} - 3) \lvert V_i \rvert \ge n^{1/k} \lvert V_i \rvert$, vì $n^{1/k} \ge 1$.

*Kết thúc.* Theo @eq:zara-growth, $\lvert V_k \rvert > (n^{1/k})^k \lvert V_0 \rvert = n$. Nhưng $G'$ có không quá $n$ đỉnh. Vậy $G'$ chứa $C_{2k}$.
:::

@fig:zara-levels (b) cho thấy sự tăng của các tầng trong một đồ thị không có chu trình ngắn.

::: figure fig:zara-levels {fig=d7-zara-levels width=1}
(a) Khẳng định với $k = 4$, $i = 3$ và $j = 1$. Các tầng $V_1$, $V_2$, $V_3$, $V_4$ đi từ trái sang phải. Gốc $x$ ở bên trái. Đường đi vẽ đậm $P$ có độ dài 4 giữa $V_3$ và $V_4$ nối $a \in A$ với $b \in B$, và cây nối cả hai với $y$ bằng các đường đi có độ dài 2. Hợp lại, chúng là một chu trình có độ dài 8. (b) Kích thước của các tầng tính từ một điểm trong đồ thị của @sec:zara-wenger với $k = 3$ và $p = 5$, không chứa $C_4$ và không chứa $C_6$. Các tầng từ 0 đến 6 có 1, 5, 20, 80, 100, 40, 4 đỉnh. Đường nét đứt có các giá trị $5 \cdot 4^{i-1}$: đến tầng $k = 3$, mọi hành trình không quay ngược lại đều kết thúc ở một đỉnh mới.
:::

Chứng minh dùng một cận dưới yếu cho các bậc, và hằng số có thể được cải thiện. J. Verstraëte dùng cùng bổ đề này để tìm các chu trình có nhiều độ dài chẵn liên tiếp [@verstraete2000]. Chưa ai biết liệu $\operatorname{ex}(n, C_{2k})$ có cấp $n^{1 + 1/k}$ hay không với $k = 4$ hoặc với bất kỳ $k \ge 6$ nào. Với $k = 2, 3, 5$ thì có, như mục tiếp theo chỉ ra.

::: pitfall pit:zara-girth (Cấm một độ dài không có nghĩa là chu vi vòng lớn)
Định lý chỉ cấm một độ dài. Một đồ thị không chứa $C_6$ có thể có nhiều tam giác và nhiều chu trình 4 đỉnh. Một ví dụ là $K_{2, n-2}$ cùng với một cạnh nối hai đỉnh của lớp nhỏ. Đồ thị này có $2(n - 2) + 1$ cạnh. Bây giờ ta cấm mọi chu trình có độ dài không quá $2k$, tức là [[girth|chu vi vòng]] phải lớn hơn $2k$. Khi đó phép đếm các tầng không cần bổ đề nào, và chỉ có thể có không quá $n^{1 + 1/k} + n$ cạnh (@exr:zara-girth-deletion). Số mũ trong cả hai cận trên là như nhau.
:::

## Đồ thị theta

::: definition def:zara-theta (Đồ thị theta)
Cho $k \ge 2$ và $\ell \ge 2$. **Đồ thị theta** $\theta_{k, \ell}$ gồm hai đỉnh và $\ell$ đường đi có độ dài $k$ nối chúng, và các đường đi này không có đỉnh chung nào khác.
:::

Vậy $\theta_{k,2} = C_{2k}$ và $\theta_{2,\ell} = K_{2,\ell}$. Đồ thị $\theta_{k,\ell}$ có $2 + \ell (k - 1)$ đỉnh và $k \ell$ cạnh. R. J. Faudree và M. Simonovits chứng minh rằng $\operatorname{ex}(n, \theta_{k,\ell}) \le c \, n^{1 + 1/k}$ với một hằng số $c$ phụ thuộc vào $k$ và $\ell$ [@faudreesimonovits1983]. @exr:zara-theta cho một chứng minh với $\theta_{3,3}$. Vậy ta có thể cấm đồ thị có nhiều đường đi, mà số mũ không thay đổi. Với các đồ thị theta có nhiều đường đi, số mũ này đã được biết là đúng với mọi $k$. D. Conlon chứng minh rằng với mỗi $k \ge 2$, có một $\ell$ sao cho $\operatorname{ex}(n, \theta_{k,\ell}) \ge c \, n^{1 + 1/k}$ với một hằng số $c > 0$ [@conlon2019]. Ta phát biểu cả hai sự kiện này mà không chứng minh.

::: check chk:zara-even-cycles
1. Tô các đỉnh của một chu trình có 8 đỉnh và dây cung $v_0 v_3$ sao cho không có đường đi nào có độ dài 2 với hai đầu mút khác màu. Có bao nhiêu cách tô như vậy dùng cả hai màu?
2. Chứng minh của @thm:zara-bondy-simonovits dùng việc $G'$ là đồ thị hai phía ở chỗ nào?
3. Định lý cho cận nào cho $\operatorname{ex}(n, C_4)$, và cận này so với @thm:tur-kst như thế nào?
:::
