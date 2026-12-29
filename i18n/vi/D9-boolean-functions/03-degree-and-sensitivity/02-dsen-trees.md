---
title: "Cây quyết định và chứng chỉ"
source: content/D9-boolean-functions/03-degree-and-sensitivity/02-dsen-trees.md
source_hash: "0e0075b0"
translator: agent
reviewed_by: ""
---

Nhắc lại hàm trong @ex:wcub-selector: bit thứ nhất chọn, nên $f(x) = x_2$ khi $x_1 = 1$ và $f(x) = x_3$ khi $x_1 = -1$. Bạn có thể tính $f$ bằng hai câu hỏi. Trước hết hỏi $x_1$. Nếu câu trả lời là $1$, hỏi $x_2$ và trả về nó; nếu không, hỏi $x_3$ và trả về nó. @fig:dsen-tree vẽ cách làm này thành một cây. Mỗi đầu vào cần hai câu hỏi, dù $f$ phụ thuộc vào cả ba bit. Mục này đếm những câu hỏi như vậy, và nó đếm các bit mà một chứng minh ngắn cho giá trị của hàm phải chỉ ra.

::: figure fig:dsen-tree {fig=d9-dsen-tree width=0.6}
Một cây quyết định độ sâu 2 cho hàm trong đó $x_1$ chọn $x_2$ hoặc $x_3$. Gốc hỏi $x_1$, cạnh bên trái là câu trả lời $1$ và cạnh bên phải là câu trả lời $-1$. Bốn lá mang các giá trị. Cây đọc hai bit trên mỗi đầu vào và phụ thuộc vào ba bit.
:::

## Cây quyết định

::: definition def:dsen-tree (Cây quyết định) {lean="none: planned for Math3/D9/Ch03Sensitivity.lean, which is not written yet"}
Một **cây quyết định của hàm Boole** $n$ bit là một cây hữu hạn có gốc với các nhãn sau. Mỗi đỉnh trong mang một chỉ số $i \in [n]$ và có hai đỉnh con, một cho câu trả lời $x_i = 1$ và một cho câu trả lời $x_i = -1$. Mỗi lá mang một giá trị trong $\{-1, 1\}$. Trên đầu vào $x$, cây bắt đầu từ gốc. Tại mỗi đỉnh trong có nhãn $i$, nó đi tới đỉnh con ứng với câu trả lời $x_i$, và nó trả về giá trị của lá mà nó tới được. Cây *tính* $f$ nếu nó trả về $f(x)$ trên mỗi đầu vào $x$. *Độ sâu* của cây là số cạnh lớn nhất trên một đường đi từ gốc tới một lá. *Độ sâu cây quyết định* $D(f)$ là độ sâu nhỏ nhất của một cây tính $f$.
:::

Một hàm hằng có một cây với một lá và không có câu hỏi nào, nên $D(f) = 0$. Ngược lại, một cây độ sâu 0 trả về cùng một giá trị trên mọi đầu vào, nên $D(f) = 0$ chỉ với hai hàm hằng. Mặt khác, cây hỏi $x_1, x_2, \dots, x_n$ theo thứ tự này trên mỗi đường đi có $2^n$ lá, mỗi lá cho một đầu vào, và nó tính được mọi $f$. Vậy $D(f)$ là một số nguyên từ $0$ đến $n$. Một đường đi có thể hỏi cùng một chỉ số hai lần, nhưng câu trả lời thứ hai đã biết trước, nên ta có thể bỏ câu hỏi đó. Do đó ta có thể giả sử rằng không đường đi nào hỏi lặp lại một chỉ số.

::: example ex:dsen-maj-depth (Hàm đa số cần cả ba bit)
Ta chỉ ra $D(\mathrm{Maj}_3) = 3$. Lấy một cây bất kỳ có độ sâu không quá 2, trong đó không đường đi nào hỏi một bit hai lần. Theo dõi đầu vào được chọn bởi các câu trả lời sau: câu hỏi thứ nhất nhận câu trả lời $1$, và câu hỏi thứ hai nhận câu trả lời $-1$. Sau hai câu hỏi, một phiếu đã biết là $1$ và một phiếu đã biết là $-1$. Phiếu thứ ba quyết định, và nó vẫn có thể là $1$ hoặc $-1$. Vậy lá trả về một giá trị không chính xác cho một trong hai đầu vào này. Một đường đi dừng sớm hơn còn để ngỏ nhiều hơn nữa. Cây hỏi cả ba bit có độ sâu 3.
:::

Lập luận này là một *lập luận đối thủ*: ta trả lời các câu hỏi của cây theo cách giữ cho giá trị còn ngỏ lâu nhất có thể. Những lập luận như vậy cho các cận dưới của $D(f)$.

## Chứng chỉ

Một cây chứng minh giá trị của nó bằng các câu trả lời trên đường đi của nó. Có thể có một chứng minh ngắn hơn. Với hàm chọn tại $x = (1, 1, -1)$, hai bit $x_1 = 1$ và $x_2 = 1$ cố định giá trị $1$, dù $x_3$ bằng bao nhiêu. Một tập bit như vậy là một chứng chỉ.

::: definition def:dsen-certificate (Chứng chỉ) {lean="none: planned for Math3/D9/Ch03Sensitivity.lean, which is not written yet"}
Cho $f$ là một hàm Boole trên $n$ bit và $x$ là một điểm. Một tập $S \subseteq [n]$ là một *chứng chỉ* của $f$ tại $x$ nếu $f(y) = f(x)$ với mỗi $y$ có $y_i = x_i$ với mọi $i \in S$. Số $C(f, x)$ là kích thước nhỏ nhất của một chứng chỉ tại $x$. **Độ phức tạp chứng chỉ** của $f$ là $C(f) = \max_x C(f, x)$. Các dạng một phía là

$$ C^1(f) = \max_{f(x) = -1} C(f, x) , \qquad C^0(f) = \max_{f(x) = 1} C(f, x) , $$

tức là các giá trị lớn nhất trên các điểm mà tại đó $f$ là “đúng” và trên các điểm mà tại đó $f$ là “sai”. Giá trị lớn nhất trên một tập rỗng các điểm là $0$.
:::

Vậy $C(f) = \max(C^0(f), C^1(f))$. Tập $[n]$ là một chứng chỉ tại mỗi điểm, nên cả ba số đều nằm giữa $0$ và $n$. Tập rỗng là một chứng chỉ tại $x$ khi và chỉ khi $f$ là hàm hằng. Vậy với một hàm hằng cả ba số đều bằng $0$, và với một hàm không phải hằng thì cả $C^0$ và $C^1$ đều ít nhất bằng 1.

Với $\mathrm{OR}_n$, một điểm “đúng” có một tọa độ $x_i = -1$ nào đó, và riêng tọa độ đó là một chứng chỉ. Vậy $C^1(\mathrm{OR}_n) = 1$. Tại điểm “sai” duy nhất $(1, \dots, 1)$, một tập $S \ne [n]$ bỏ sót một $j$ nào đó, và việc đổi $x_j$ thành $-1$ làm giá trị thành “đúng”. Vậy $C^0(\mathrm{OR}_n) = n$. Một phía có thể nhỏ trong khi phía kia lớn.

## Ba bất đẳng thức

::: proposition prop:dsen-certificates (Cây và chứng chỉ) {lean="none: planned for Math3/D9/Ch03Sensitivity.lean, which is not written yet"}
Mọi hàm Boole $f$ đều thỏa mãn

$$ C(f) \le D(f) \le C^0(f) \, C^1(f) \qquad \text{và} \qquad \deg f \le D(f) . $$
:::

::: proof
Kế hoạch: một đường đi của cây là một chứng chỉ, và điều này cho bất đẳng thức thứ nhất. Với bất đẳng thức thứ hai, ta hỏi các bit của một chứng chỉ tại một điểm “đúng” hết lần này đến lần khác, và ta chỉ ra rằng mỗi vòng làm các chứng chỉ tại các điểm “sai” ngắn đi. Với bậc, ta viết $f$ thành một tổng theo các lá.

*Bất đẳng thức thứ nhất.* Lấy một cây độ sâu $D(f)$ tính $f$, và một điểm $x$. Gọi $S$ là tập các chỉ số trên đường đi của $x$. Một điểm $y$ trùng với $x$ trên $S$ nhận cùng các câu trả lời, nên nó tới cùng một lá, và $f(y) = f(x)$. Vậy $S$ là một chứng chỉ, và $C(f, x) \le |S| \le D(f)$.

*Hạn chế.* Cố định các tọa độ trong một tập $T$ ở các giá trị $a$, và gọi $g$ là hàm của các tọa độ còn lại. Nếu $S$ là một chứng chỉ của $f$ tại một điểm $(z, a)$ thì $S \setminus T$ là một chứng chỉ của $g$ tại $z$. Các điểm “sai” của $g$ là các điểm “sai” của $f$, và điều tương tự đúng với các điểm “đúng”. Vậy $C^0(g) \le C^0(f)$ và $C^1(g) \le C^1(f)$.

*Bất đẳng thức thứ hai.* Ta quy nạp theo $k = C^0(f)$, cho mọi hàm Boole trên mọi số bit cùng một lúc. Nếu $k = 0$ thì hoặc $f$ không có điểm “sai” nào, hoặc tập rỗng là chứng chỉ tại một điểm “sai”. Trong cả hai trường hợp $f$ là hàm hằng, và $D(f) = 0$.

Cho $k \ge 1$. Khi đó $f$ không phải hàm hằng, nên nó có một điểm “đúng”. Chọn một điểm “đúng” $y$ và một chứng chỉ $T$ tại $y$ với $|T| \le C^1(f)$. Cây bắt đầu bằng mọi câu hỏi cho các bit trong $T$, tức là một cây đầy đủ độ sâu $|T|$. Với mỗi câu trả lời $a \in \{-1, 1\}^T$, sau đó ta phải tính hạn chế $g_a$.

Ta khẳng định $C^0(g_a) \le k - 1$. Cho $z$ là một điểm “sai” của $g_a$, nên $x = (z, a)$ là một điểm “sai” của $f$. Cho $S$ là một chứng chỉ của $f$ tại $x$ với $|S| \le k$. Nếu $S \cap T = \emptyset$ thì có một điểm trùng với $x$ trên $S$ và trùng với $y$ trên $T$. Giá trị của nó là $1$ theo $S$ và là $-1$ theo $T$, điều này không thể xảy ra. Vậy $S$ giao với $T$, và $S \setminus T$ là một chứng chỉ của $g_a$ tại $z$ có không quá $k - 1$ phần tử. Nếu $g_a$ không có điểm “sai” nào thì $C^0(g_a) = 0 \le k - 1$.

Theo giả thiết quy nạp, $D(g_a) \le C^0(g_a) \, C^1(g_a) \le (k - 1) \, C^1(f)$. Toàn bộ cây có độ sâu không quá $|T| + (k - 1) C^1(f) \le k \, C^1(f)$.

*Bậc.* Lấy một cây độ sâu $D(f)$ trong đó không đường đi nào hỏi lặp lại một chỉ số. Với một lá $\ell$, gọi $p_\ell(x)$ là tích các thừa số $\frac{1}{2}(1 + b x_i)$ theo các câu hỏi $i$ trên đường đi tới $\ell$, với $b$ là câu trả lời trên cạnh đó. Mỗi thừa số bằng $1$ khi $x_i = b$ và bằng $0$ trong trường hợp ngược lại. Vậy $p_\ell(x) = 1$ khi $x$ tới $\ell$ và $p_\ell(x) = 0$ trong trường hợp ngược lại, và

$$ f(x) = \sum_{\ell} v_\ell \, p_\ell(x) , $$ {#eq:dsen-leaves}

trong đó $v_\ell$ là giá trị của lá. Mỗi $p_\ell$ là một tích của không quá $D(f)$ thừa số theo các biến khác nhau. Vậy vế phải là một đa thức đa tuyến tính bậc không quá $D(f)$. Theo tính duy nhất trong @thm:wcub-expansion, nó là khai triển của $f$, và $\deg f \le D(f)$.
:::

Với hàm chọn, các lá của @fig:dsen-tree cho $f = \frac{1 + x_1}{2} x_2 + \frac{1 - x_1}{2} x_3$, sau khi ta gộp hai lá dưới mỗi câu hỏi. Đây là công thức của @ex:wcub-selector. Với $\mathrm{Maj}_3$, bậc là 3, và @ex:dsen-maj-depth cho $D = 3$, nên ở đây $\deg f = D(f)$. Độ phức tạp chứng chỉ của $\mathrm{Maj}_3$ là 2, vì hai phiếu bằng nhau cố định kết quả. Vậy có thể xảy ra $C < D$.

::: example ex:dsen-and-or (Một trường hợp chặt của bất đẳng thức thứ hai)
Cho $f$ là AND của $m$ bản sao của OR, mỗi bản sao trên một khối riêng gồm $m$ bit, nên $n = m^2$. Hàm này là “đúng” khi mỗi khối chứa một tọa độ bằng $-1$. Một điểm “đúng” có chứng chỉ gồm một tọa độ bằng $-1$ trong mỗi khối, nên $C^1(f) \le m$. Một điểm “sai” có một khối gồm $m$ tọa độ bằng $1$, và khối này là một chứng chỉ, nên $C^0(f) \le m$.

Ta chỉ ra $D(f) = m^2$ bằng một lập luận đối thủ. Trả lời $1$ cho mỗi câu hỏi, trừ khi câu hỏi đó hỏi bit cuối cùng chưa đọc của khối của nó; khi đó trả lời $-1$. Trước khi mọi bit được đọc, có một khối $B$ còn một bit chưa đọc, và mọi bit đã đọc của $B$ đều có câu trả lời $1$. Mỗi khối khác hoặc đã được đọc hết với một câu trả lời $-1$, hoặc cho đến lúc đó chỉ có các câu trả lời $1$. Đặt mọi bit chưa đọc bằng $-1$: khi đó mỗi khối là “đúng” và $f = -1$. Đặt mọi bit chưa đọc bằng $1$: khi đó $B$ là “sai” và $f = 1$. Vậy không lá nào cho giá trị chính xác trước khi cả $m^2$ bit được đọc. Vậy $m^2 = D(f) \le C^0 C^1 \le m^2$, nên $C^0 = C^1 = m$ và bất đẳng thức thứ hai là một đẳng thức.
:::

Hai lỗi hay gặp. Thứ nhất, một chứng chỉ thuộc về một điểm: $\{1, 2\}$ là chứng chỉ của hàm chọn tại $(1, 1, -1)$ nhưng không phải tại $(-1, 1, -1)$. Thứ hai, $C(f)$ là giá trị lớn nhất theo $x$ của kích thước chứng chỉ nhỏ nhất tại $x$, chứ không phải kích thước của một tập là chứng chỉ tại mọi điểm.

Chương trình của chúng ta tìm $D(f)$ bằng đệ quy theo các hạn chế. Một hạn chế là một cặp: tập `fixed` các tọa độ cố định và các giá trị của chúng trong `z`, theo quy ước về bit của Chương 1. Độ sâu bằng 0 nếu $f$ là hàm hằng trên hạn chế; nếu không, độ sâu bằng 1 cộng với giá trị nhỏ nhất đạt được khi chọn bit tiếp theo.

```go file=examples/D9/measures/measures.go region=depth
memo := map[[2]int]int{}
var depth func(fixed, z int) int
depth = func(fixed, z int) int {
    if fixes(v, z, fixed) {
        return 0
    }
    key := [2]int{fixed, z}
    if d, ok := memo[key]; ok {
        return d
    }
    best := n
    for i := 0; i < n; i++ {
        if fixed&(1<<i) == 0 {
            a := depth(fixed|1<<i, z)      // the child with x_{i+1} = 1
            b := depth(fixed|1<<i, z|1<<i) // the child with x_{i+1} = -1
            best = min(best, 1+max(a, b))
        }
    }
    memo[key] = best
    return best
}
return depth(0, 0)
```

Nó xác nhận $D = 2$ với hàm chọn, $D = 3$ với $\mathrm{Maj}_3$, và $D = 4$ và $D = 9$ với AND của các OR khi $m = 2$ và $m = 3$.

::: check chk:dsen-trees

1. Tìm $C^0$, $C^1$ và $D$ của $\mathrm{AND}_2$.
2. Tìm một chứng chỉ kích thước 2 của $\mathrm{Maj}_3$ tại $(1, -1, -1)$. Có chứng chỉ kích thước 1 không?
3. Một cây có độ sâu 3. Bậc lớn nhất có thể của hàm mà nó tính là bao nhiêu? Hàm nào trên 3 bit đạt bậc đó?
:::
