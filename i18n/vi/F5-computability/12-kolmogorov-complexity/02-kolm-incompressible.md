---
title: "Các xâu không nén được"
source: content/F5-computability/12-kolmogorov-complexity/02-kolm-incompressible.md
source_hash: "f1b77a01"
translator: agent
reviewed_by: ""
---

Các chương trình ngắn thì khan hiếm. Có $2^k$ chương trình độ dài $k$, nên số chương trình ngắn hơn $n$ là
$$ 1 + 2 + 4 + \dots + 2^{n - 1} = 2^n - 1 , $$
ít hơn một so với số xâu độ dài $n$. Mỗi chương trình in ra nhiều nhất một xâu. Vậy có một xâu độ dài $n$ không có mô tả nào ngắn hơn chính nó.

::: definition def:kolm-incompressible (Chuỗi không nén được)
Cho $c \ge 0$. Một xâu $x$ là *không nén được $c$ bit* nếu $C(x) \ge |x| - c$. Nó là một **chuỗi không nén được** nếu $C(x) \ge |x|$.
:::

::: lean def:kolm-incompressible
:::

::: theorem thm:kolm-incompressible (Các xâu không nén được tồn tại) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $0 \le c \le n$. Có ít nhất $2^n - 2^{n - c} + 1$ xâu độ dài $n$ không nén được $c$ bit. Nói riêng, với mỗi $n$ có một xâu độ dài $n$ không nén được.
:::

::: proof
Một xâu $x$ với $C(x) < n - c$ có một $U$-mô tả độ dài nhỏ hơn $n - c$. Có $2^{n - c} - 1$ xâu độ dài nhỏ hơn $n - c$, và mỗi xâu là mô tả của nhiều nhất một xâu. Vậy có nhiều nhất $2^{n - c} - 1$ xâu độ dài $n$ không phải là không nén được $c$ bit. Với $c = 0$, cận này là $2^n - 2^n + 1 = 1$.
:::

Chứng minh không hề dùng đến việc $U$ là gì: nó đúng với mọi máy. Vậy ta có thể kiểm tra nó trên $D$, bằng cách liệt kê mọi chương trình và chạy chúng.

::: algorithm alg:kolm-count (Lập luận đếm bằng cách liệt kê)
Đầu vào: một độ dài $n$ và một mức thiếu hụt $c$ với $0 \le c \le n$.

1. Với mỗi xâu $p$ độ dài nhỏ hơn $n - c$, theo thứ tự: nếu $D(p)$ xác định và có độ dài $n$ thì đưa $D(p)$ vào một tập $S$.
2. Trả về $|S|$, số xâu độ dài $n$ với $C_D(x) < n - c$, và cận $2^{n - c} - 1$.
:::

```go file=examples/F5/kolm/count.go region=count
seen := map[string]bool{}
for _, p := range Programs(n - c) {
    if x, ok := RunD(p); ok && len(x) == n {
        seen[x] = true
    }
}
return CountRow{N: n, C: c, Short: len(seen), Bound: 1<<(n-c) - 1}
```

`Count` chạy thuật toán với mọi $n \le 16$ và $c \le n$, và phép kiểm thử so mỗi số đếm với cận và với `DescribeD`. Với $n = 16$ và $c = 0$, nó tìm được $256$ xâu, là các xâu $uu$ với $|u| = 8$, so với cận $65535$. Vậy $65280$ trong số $65536$ xâu độ dài $16$ có $C_D(x) \ge 16$. Với $c = 4$, nó tìm được $16$ xâu, là các xâu $u^4$ với $|u| = 4$, so với cận $4095$. @fig:kolm-counting minh họa cả hai phía.

::: figure fig:kolm-counting {fig=f5-kolm-counting width=1.0}
Bên trái: $7$ xâu độ dài nhỏ hơn $3$ và $8$ xâu độ dài $3$. Ngay cả khi mỗi chương trình ngắn in ra một xâu độ dài $3$ khác nhau, xâu $111$ vẫn bị bỏ lại. Bên phải: với $n = 1, \dots, 16$, cận $2^n - 1$ và số xâu độ dài $n$ với $C_D(x) < n$, lấy từ `Count`, ở những chỗ số này khác không, trên thang các lũy thừa của $2$.
:::

Vậy một xâu sinh ra bởi $n$ lần tung đồng xu cân đối là không nén được $c$ bit với xác suất lớn hơn $1 - 2^{-c}$. Kolmogorov đề xuất gọi các xâu không nén được là ngẫu nhiên [@kolmogorov1965]. Một mẫu mà một chương trình có thể tìm ra, chẳng hạn số chữ số $0$ nhiều hơn hẳn số chữ số $1$, cho một mô tả ngắn.

Vậy câu hỏi “xâu này có ngẫu nhiên không?” có câu trả lời, nhưng @sec:kolm-uncomputable cho thấy không chương trình nào tìm ra được câu trả lời đó. Với các dãy vô hạn, Martin-Löf đưa ra một định nghĩa bằng các phép kiểm định hiệu quả [@martinlof1966], và @sec:kolm-prefix phát biểu mối liên hệ của nó với độ phức tạp.

::: check chk:kolm-incompressible
1. Có nhiều nhất bao nhiêu xâu độ dài $20$ có $C(x) < 15$?
2. Hãy chứng minh rằng $C$ không bị chặn, bằng cách dùng @thm:kolm-incompressible.
3. Vì sao phép đếm không cho xâu độ dài $n$ nào với $C_D(x) < n$ khi $n \le 9$?
:::
