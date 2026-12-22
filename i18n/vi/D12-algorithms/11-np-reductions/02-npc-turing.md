---
title: "Máy Turing và thời gian đa thức"
source: content/D12-algorithms/11-np-reductions/02-npc-turing.md
source_hash: "296d9f5a"
translator: agent
reviewed_by: ""
---

## Máy một băng

Máy RAM theo từ của Chương 1 đếm tốt các bước của các chương trình thực tế. Với các cận dưới và với các lớp của chương này, một mô hình đơn giản hơn thì dễ lập luận hơn. A. M. Turing đưa ra nó năm 1936 [@turing1937].

::: definition def:npc-turing-machine (Máy Turing)
Một **máy Turing** $M$ có một tập hữu hạn $Q$ các trạng thái và một bảng chữ cái băng hữu hạn $\Gamma$ chứa $0$, $1$ và ký hiệu trống $\sqcup$. Tập $Q$ chứa một trạng thái bắt đầu $q_0$, một trạng thái chấp nhận $q_{\mathrm{acc}}$ và một trạng thái từ chối $q_{\mathrm{rej}}$. Máy có một hàm chuyển
$$
\delta: (Q \setminus \{q_{\mathrm{acc}}, q_{\mathrm{rej}}\}) \times \Gamma \to Q \times \Gamma \times \{\mathrm{L}, \mathrm{R}\} .
$$
Băng là một hàng ô $0, 1, 2, \dots$. Lúc bắt đầu, đầu vào $x$ nằm trong các ô $0, \dots, |x| - 1$, mọi ô khác chứa $\sqcup$, đầu đọc ở ô 0 và trạng thái là $q_0$. Trong một bước với $\delta(q, a) = (q', b, D)$, trong đó $a$ là ký hiệu dưới đầu đọc, máy viết $b$, dịch đầu đọc một ô sang trái hoặc sang phải, và chuyển sang $q'$. Một bước dịch sang trái tại ô 0 giữ đầu đọc ở ô 0. Máy dừng khi nó chuyển sang $q_{\mathrm{acc}}$ hoặc $q_{\mathrm{rej}}$, và nó chấp nhận $x$ trong trường hợp thứ nhất.
:::

::: lean def:npc-turing-machine
:::

Một cấu hình gồm trạng thái, nội dung của băng và vị trí của đầu đọc. Mỗi bước thay đổi cấu hình tại một chỗ, và lần chạy trên $x$ là dãy các cấu hình từ lúc bắt đầu. Máy là tất định: mỗi cấu hình có nhiều nhất một cấu hình kế tiếp. Một máy quyết định $L$ nếu nó dừng trên mọi đầu vào và chấp nhận đúng các xâu của $L$. Thời gian của nó trên $x$ là số bước của lần chạy, và thời gian chạy của nó là
$$
t_M(n) = \max \{ \text{thời gian của } M \text{ trên } x : |x| = n \} .
$$
Hàm Go `Run` thực hiện các bước. Nó lưu $\delta$ dưới dạng một map, và một cặp $(q, a)$ không có mục nào đưa máy tới $q_{\mathrm{rej}}$.

::: algorithm alg:npc-turing-run (Chạy một máy Turing)
Đầu vào: một máy $M$, một xâu $x$ và một cận $T$.

1. viết $x$ lên băng, đặt $q = q_0$, đầu đọc $h = 0$ và $s = 0$
2. chừng nào $s < T$:
3. $\quad$ nếu $q = q_{\mathrm{acc}}$ hoặc $q = q_{\mathrm{rej}}$: trả về câu trả lời và $s$
4. $\quad$ cho $\delta(q, \text{tape}[h]) = (q', b, D)$; viết $b$ tại $h$, dịch $h$ theo $D$, đặt $q = q'$ và $s = s + 1$
5. trả về “chưa dừng”
:::

```go file=examples/D12/np/turing.go region=turing-run
tape := []byte(input)
if len(tape) == 0 {
    tape = []byte{'_'}
}
state, head := m.Start, 0
for steps < limit {
    if state == m.Accept || state == m.Reject {
        return state == m.Accept, true, steps
    }
    a, ok := m.Delta[Key{state, tape[head]}]
    if !ok {
        return false, true, steps
    }
    tape[head] = a.Write
    head += a.Move
    if head < 0 {
        head = 0 // the head stays at the left end
    }
    if head == len(tape) {
        tape = append(tape, '_') // the tape grows to the right with blanks
    }
    state = a.State
    steps++
}
```

::: example ex:npc-palindromes (Một máy cho các xâu đối xứng)
Một xâu đối xứng đọc giống nhau theo cả hai chiều, như 1001. Máy của @fig:npc-turing quyết định các xâu đối xứng trên $\{0, 1\}$. Ở trạng thái $s$, nó đọc ký hiệu đầu tiên $c$, thay nó bằng $\sqcup$, và chuyển sang $r_c$, trạng thái nhớ $c$. Ở $r_c$, nó chạy sang phải tới ký hiệu trống đầu tiên rồi lùi lại một bước, ở trạng thái $c_c$. Nếu ký hiệu cuối không là $c$, thì không có bước nào và máy từ chối. Ngược lại, nó xóa ký hiệu cuối rồi chạy sang trái ở trạng thái $b$ tới ký hiệu trống đầu tiên, và bắt đầu lại từ ô bên phải một ô. Trên một đầu vào độ dài $n$, mỗi vòng tốn nhiều nhất $n + 2$ bước và loại bỏ hai ký hiệu. Trường hợp xấu nhất, một xâu đối xứng, mất đúng $(n + 1)(n + 2)/2$ bước. Các phép thử của `Palindromes` kiểm tra điều này với mọi xâu có $n \le 12$.
:::

::: figure fig:npc-turing {fig=d12-npc-turing width=1.0}
Trái: băng của máy cho xâu đối xứng sau 3 bước trên 1001. Chữ số 1 đầu tiên đã bị xóa, và đầu đọc ở ô thứ tư, ở trạng thái $r_1$. Phải: bảng các bước của nó. Một mục cho trạng thái mới, ký hiệu được viết và hướng dịch; “$-$” nghĩa là từ chối. Mục có màu nhấn là bước tiếp theo.
:::

Một máy có nhiều băng không quyết định thêm bài toán nào trong thời gian đa thức. J. Hartmanis và R. E. Stearns chỉ ra rằng một máy có $k$ băng chạy trong thời gian $t(n) \ge n$ có thể được mô phỏng bởi một máy một băng trong thời gian $O(t(n)^2)$ [@hartmanis1965], và @exr:npc-one-tape yêu cầu một chứng minh. Các xâu đối xứng cho thấy một mức mất mát nào đó là cần thiết. Một máy hai băng sao chép đầu vào và so sánh ngược lại trong $O(n)$ bước. F. C. Hennie chứng minh rằng mọi máy một băng cho các xâu đối xứng cần $\Omega(n^2)$ bước [@hennie1965].

Máy RAM theo từ cũng được mô phỏng với một mức mất mát đa thức. Phác thảo: một máy với một vài băng lưu bộ nhớ của RAM như một danh sách các cặp (địa chỉ, nội dung) trên một băng. Một bước của RAM tra các toán hạng của nó trong danh sách, tính toán trên các số $O(\log n)$ bit, và viết kết quả. Sau $T$ bước, danh sách có nhiều nhất $T$ cặp, nên mỗi bước của RAM tốn nhiều nhất $q(T + n)$ bước của máy với một đa thức $q$, và cả lần chạy nhiều nhất $T q(T + n)$. Một máy Turing cũng là một chương trình, nên hai mô hình giải cùng các bài toán trong thời gian đa thức.

## Lớp P

::: definition def:npc-class-p (Thời gian đa thức và lớp P)
Một máy chạy trong **thời gian đa thức** nếu $t_M(n) = O(n^k)$ với một hằng số $k$. **Lớp P** là tập các bài toán quyết định mà một máy Turing nào đó quyết định trong thời gian đa thức.
:::

::: lean def:npc-class-p
:::

Theo các phép mô phỏng ở trên, P không đổi với các máy nhiều băng và với máy RAM theo từ có các từ $O(\log n)$ bit. Theo @prop:npc-encodings, nó không phụ thuộc vào việc chọn giữa các mã hóa liên hệ đa thức. A. Cobham đề xuất năm 1965 coi các hàm tính được trong thời gian đa thức là các hàm khả thi, và lập luận rằng lớp này không phụ thuộc vào mô hình [@cobham1965]. Cùng năm đó, J. Edmonds gọi một thuật toán là tốt nếu thời gian của nó bị chặn bởi một đa thức theo kích thước của đầu vào, và đưa ra một thuật toán loại này cho cặp ghép trong đồ thị tổng quát [@edmonds1965]. Luận đề Cobham-Edmonds đồng nhất các bài toán giải được trong thực tế với P.

Luận đề này là một quy tắc kinh nghiệm, không phải một định lý. Một thuật toán $n^{100}$ bước thuộc P và vô dụng. Một thuật toán $1.0001^n$ bước là hàm mũ, và nó nhanh hơn một thuật toán $n^5$ bước với $2 \le n \le 10^5$. Quy tắc này vẫn vạch ra một đường không dịch chuyển khi thay đổi mô hình và mã hóa.

Nhiều bài toán của tập này thuộc P, ở dạng quyết định của chúng. Một đường đi ngắn nhất có trọng số nhiều nhất $w$ tồn tại hay không được quyết định bằng @alg:gra-bellman-ford, mất $O(nm)$ bước. Một luồng có giá trị ít nhất $v$ tồn tại hay không được quyết định bằng @thm:flw-edmonds-karp, trong $O(nm^2)$ bước. Một dãy con chung có độ dài ít nhất $\ell$ tồn tại hay không được quyết định bằng @alg:dyp-lcs, trong $O(|x| |y|)$ bước. Các số trong đầu vào được viết ở dạng nhị phân và mỗi thao tác là một bước của máy RAM theo từ, nên các cận này là đa thức theo kích thước. Bảng cho bài toán cái túi của @thm:dyp-knapsack thì không, như @sec:npc-problems đã giải thích.

::: check chk:npc-turing
1. Chạy máy cho xâu đối xứng trên 010 và trên 0110, và đếm số bước.
2. Thay đổi máy sao cho nó chấp nhận các xâu dạng $0^k 1^k$ với $k \ge 0$. Nó mất bao nhiêu bước?
3. Bài toán “$G$ có một đường đi từ $s$ tới $t$ không?” có thuộc P không? Nêu tên một thuật toán.
:::
