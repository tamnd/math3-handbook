---
title: "Mảng hậu tố"
source: content/D12-algorithms/10-strings/06-str-suffix-array.md
source_hash: "754a4de2"
translator: agent
reviewed_by: ""
---

## Sắp xếp các hậu tố

Các bộ so khớp cho tới giờ đọc toàn bộ văn bản cho mỗi mẫu. Khi một văn bản được tìm kiếm nhiều lần, như một bộ gen hay một thư viện sách, thì đáng công chuẩn bị văn bản một lần. Mỗi lần xuất hiện của $p$ trong $s$ là một tiền tố của một hậu tố của $s$. Nếu các hậu tố được sắp xếp, các hậu tố bắt đầu bằng $p$ đứng cạnh nhau, và một phép tìm kiếm nhị phân tìm ra chúng.

Thứ tự là thứ tự của một cuốn từ điển. Với các từ $u \ne v$, cho $u < v$ nếu $u$ là một tiền tố thực sự của $v$, hoặc nếu $u_j < v_j$ tại vị trí đầu tiên $j$ mà chúng khác nhau. Đây là thứ tự từ điển. Nó là một thứ tự toàn phần trên các từ, và nó là thứ tự của phép so sánh `u < v` giữa các xâu trong Go.

::: definition def:str-suffix-array (Mảng hậu tố)
Cho $s$ là một từ có độ dài $n$. **Mảng hậu tố** của $s$ là hoán vị $\mathrm{sa}$ của $\{0, \dots, n - 1\}$ sao cho
$$ s[\mathrm{sa}[0]:] < s[\mathrm{sa}[1]:] < \dots < s[\mathrm{sa}[n-1]:] . $$
Nghịch đảo của nó là hạng: $\mathrm{rank}[i] = r$ khi $\mathrm{sa}[r] = i$.
:::

::: lean def:str-suffix-array
:::

Các hậu tố là phân biệt, vì chúng có độ dài khác nhau, nên thứ tự là ngặt và mảng là duy nhất. Với $s = \text{banana}$, các hậu tố đã sắp xếp là a, ana, anana, banana, na, nana, và $\mathrm{sa} = (5, 3, 1, 0, 4, 2)$. @fig:str-suffix-array liệt kê chúng cùng với mảng lcp của mục sau. Mảng chiếm $n$ từ bộ nhớ. Nó không lưu chữ cái nào, vì mỗi hậu tố được cho bởi vị trí bắt đầu của nó.

::: figure fig:str-suffix-array {fig=d12-str-suffix-array width=0.8}
Các hậu tố của banana theo thứ tự đã sắp xếp, với $\mathrm{sa}[i]$ và $\mathrm{lcp}[i]$. Các chữ cái được tô bóng của mỗi hậu tố là tiền tố chung của nó với hậu tố ở trên nó. Tổng các giá trị lcp là 6, và banana có $21 - 6 = 15$ xâu con khác rỗng phân biệt.
:::

Một thuật toán sắp xếp dựa trên so sánh sắp xếp các hậu tố với $O(n \log n)$ phép so sánh. Nhưng một phép so sánh hai hậu tố có thể đọc $n$ chữ cái, như với $s = a^n$. Vậy phương pháp trực tiếp này mất $O(n^2 \log n)$ bước trong trường hợp xấu nhất.

## Nhân đôi tiền tố

Phương pháp nhân đôi tiền tố sắp xếp các hậu tố theo $k$ chữ cái đầu của chúng, với $k = 1, 2, 4, \dots$, cho tới khi mọi hậu tố được phân biệt. Cho $r_k(i)$ là hạng của từ $s[i:i+k]$ trong số các từ $s[j:j+k]$, trong đó hạng của từ nhỏ nhất là 1 và các từ bằng nhau nhận hạng bằng nhau. Ở đây $s[i:i+k]$ có nghĩa là $s[i:]$ khi $i + k > n$, một từ ngắn hơn $k$. Đặt $r_k(i) = 0$ với $i \ge n$, điều này xếp từ rỗng dưới mọi từ khác.

::: theorem thm:str-prefix-doubling (Nhân đôi độ dài) {lean="none: thư viện này có mảng hậu tố, nhưng không có hạng của các từ con có độ dài là một lũy thừa của hai"}
Với các vị trí $i$ và $j$ của $s$ và với $k \ge 1$, $s[i:i+2k] < s[j:j+2k]$ khi và chỉ khi cặp $(r_k(i), r_k(i+k))$ nhỏ hơn $(r_k(j), r_k(j+k))$ theo thứ tự từ điển. Các từ bằng nhau khi và chỉ khi các cặp bằng nhau.
:::

::: proof
Viết $s[i:i+2k] = xy$ với $x = s[i:i+k]$ và $y = s[i+k:i+2k]$, và $s[j:j+2k] = x'y'$ theo cùng cách. Nếu $x$ và $x'$ khác nhau tại một vị trí, chỗ khác nhau đầu tiên của $xy$ và $x'y'$ nằm ở đó, và $r_k(i)$ và $r_k(j)$ so sánh như $x$ và $x'$. Nếu $x$ là một tiền tố thực sự của $x'$, thì $|x| < k$, nên $x$ chạm tới cuối $s$. Khi đó $y$ rỗng, và $xy = x$ là một tiền tố thực sự của $x'y'$; lại có $r_k(i) < r_k(j)$. Trường hợp $x'$ là một tiền tố thực sự của $x$ cũng vậy. Nếu $x = x'$, thì thứ tự của $xy$ và $x'y'$ là thứ tự của $y$ và $y'$, cũng là thứ tự của $r_k(i+k)$ và $r_k(j+k)$. Với khẳng định cuối, $xy = x'y'$ khi và chỉ khi $x = x'$ và $y = y'$, vì $y$ rỗng khi $|x| < k$.
:::

Vậy một vòng biến $r_k$ thành $r_{2k}$ bằng cách sắp xếp các cặp. Các cặp có các thành phần trong $\{0, \dots, n\}$, nên sắp xếp theo cơ số với hai lượt sắp xếp đếm sắp xếp chúng trong $O(n)$ bước (@alg:srt-radix-sort, @prop:srt-radix-correct). Nó sắp xếp theo thành phần thứ hai trước, rồi sắp xếp ổn định theo thành phần thứ nhất. Sau đó một lượt quét qua các cặp đã sắp xếp cho các hạng mới.

::: algorithm alg:str-suffix-array (Mảng hậu tố bằng nhân đôi tiền tố)
Đầu vào: một từ $s$ có độ dài $n \ge 1$.

1. với mỗi $i$, cho $r(i)$ là hạng của chữ cái $s_i$ trong số các chữ cái của $s$, và đặt $k = 1$
2. lặp:
3. $\quad$ sắp xếp các vị trí theo các cặp $(r(i), r(i+k))$, với $r(i+k) = 0$ khi $i + k \ge n$, bằng sắp xếp theo cơ số; gọi thứ tự này là $\mathrm{sa}$
4. $\quad$ cho các cặp bằng nhau cùng một hạng mới, từ 1 trở lên, theo thứ tự $\mathrm{sa}$, và thay $r$ bằng các hạng mới
5. $\quad$ nếu các hạng là $1, \dots, n$: trả về $\mathrm{sa}$; ngược lại đặt $k = 2k$
:::

```go file=examples/D12/strings/suffix.go region=suffix-array
for k := 1; ; k *= 2 {
    maxr := max(n, 256) + 1
    second := func(i int) int { // the rank of the second half, 0 if it is empty
        if i+k < n {
            return rank[i+k]
        }
        return 0
    }
    // radix sort as in Chapter 2: by the second key, then stably by the first
    sa = countingSort(sa, second, maxr)
    sa = countingSort(sa, func(i int) int { return rank[i] }, maxr)
    tmp[sa[0]] = 1
    for j := 1; j < n; j++ { // new ranks: equal pairs get equal ranks
        a, b := sa[j-1], sa[j]
        tmp[b] = tmp[a]
        if rank[a] != rank[b] || second(a) != second(b) {
            tmp[b]++
        }
    }
    copy(rank, tmp)
    if rank[sa[n-1]] == n { // all ranks distinct: done
        break
    }
}
```

Hàm Go xếp hạng các chữ cái theo giá trị byte của chúng cộng 1, điều này cho cùng thứ tự như các hạng liền nhau. Khi đó phép sắp xếp đếm của nó có $\max(n, 256) + 1$ khóa. @fig:str-doubling cho thấy các vòng cho banana.

::: figure fig:str-doubling {fig=d12-str-doubling width=0.85}
Các vòng nhân đôi tiền tố cho banana. Mỗi hàng là một hậu tố, cho bởi vị trí bắt đầu $i$ của nó. Mỗi nhóm cột cho thấy 1, 2 hoặc 4 chữ cái đầu của hậu tố và hạng của từ đó. Sau vòng cho 4 chữ cái, sáu hạng khác nhau, và chúng cho $\mathrm{sa} = (5, 3, 1, 0, 4, 2)$.
:::

Sau vòng với $2k$ chữ cái, các hạng sắp thứ tự các hậu tố theo $2k$ chữ cái đầu của chúng, theo @thm:str-prefix-doubling và quy nạp theo số vòng. Khi $2k \ge n$, $2k$ chữ cái đầu của một hậu tố là toàn bộ hậu tố, nên mọi hạng đều khác nhau. Vậy có nhiều nhất $\lceil \log_2 n \rceil$ vòng, mỗi vòng $O(n)$ bước, và phương pháp mất $O(n \log n)$ bước. Vòng lặp thường dừng sớm hơn: nó dừng khi từ con lặp lại dài nhất ngắn hơn $2k$.

## Tìm kiếm trong mảng

Cho $p$ có độ dài $m$. Các hậu tố bắt đầu bằng $p$ tạo thành một khối các phần tử liên tiếp của $\mathrm{sa}$. Thật vậy, nếu $u < v < w$ và cả $u$ và $w$ đều bắt đầu bằng $p$, thì $v$ cũng vậy. Hai phép tìm kiếm nhị phân tìm ra hai đầu của khối. Phép thứ nhất tìm $i$ nhỏ nhất có $s[\mathrm{sa}[i]:] \ge p$ khi các hậu tố được cắt còn $m$ chữ cái. Phép thứ hai tìm $i$ nhỏ nhất mà hậu tố của nó không bắt đầu bằng $p$.

::: algorithm alg:str-sa-search (Tìm kiếm trong một mảng hậu tố)
Đầu vào: một từ $s$, mảng hậu tố $\mathrm{sa}$ của nó, và một mẫu $p$ có độ dài $m$.

1. bằng tìm kiếm nhị phân, tìm $\ell$ nhỏ nhất sao cho $m$ chữ cái đầu của $s[\mathrm{sa}[\ell]:]$ không nhỏ hơn $p$
2. bằng tìm kiếm nhị phân từ $\ell$, tìm $h \ge \ell$ nhỏ nhất sao cho $s[\mathrm{sa}[h]:]$ không bắt đầu bằng $p$, hoặc $h = n$
3. trả về khối $[\ell, h)$: các lần xuất hiện của $p$ là $\mathrm{sa}[\ell], \dots, \mathrm{sa}[h - 1]$
:::

```go file=examples/D12/strings/suffix.go region=sa-search
less := func(i int) bool { // is the suffix at sa[i], cut to len(p), smaller than p?
    suf := s[sa[i]:]
    if len(suf) > len(p) {
        suf = suf[:len(p)]
    }
    return suf < p
}
lo, hi := 0, len(sa)
for lo < hi { // the first suffix that is not smaller than p
    mid := (lo + hi) / 2
    if less(mid) {
        lo = mid + 1
    } else {
        hi = mid
    }
}
first := lo
hi = len(sa)
for lo < hi { // the first suffix that does not start with p
    mid := (lo + hi) / 2
    suf := s[sa[mid]:]
    if len(suf) >= len(p) && suf[:len(p)] == p {
        lo = mid + 1
    } else {
        hi = mid
    }
}
```

::: proposition prop:str-sa-search (Chi phí của một lần tìm kiếm) {lean="none: phát biểu đếm số phép so sánh của một phép tìm kiếm nhị phân trong mảng hậu tố, mà thư viện này chưa phát biểu phép tìm kiếm này"}
@alg:str-sa-search tìm $k$ lần xuất hiện của $p$ trong $s$ với $O(m \log n)$ phép so sánh chữ cái, và liệt kê chúng trong $O(m \log n + k)$ bước.
:::

::: proof
Các hậu tố bắt đầu bằng $p$ tạo thành một khối, và các hậu tố đã cắt đứng trước khối đều nhỏ hơn $p$. Vậy dọc theo mảng, phép thử của dòng 1 sai rồi đúng, và tìm kiếm nhị phân tìm ra chỗ chuyển. Phép thử của dòng 2, “bắt đầu bằng $p$”, đúng rồi sai kể từ $\ell$. Mỗi phép tìm kiếm nhị phân thực hiện $O(\log n)$ lần dò, và mỗi lần dò so sánh nhiều nhất $m$ chữ cái.
:::

Manber và Myers giữ lcp của hai đầu của mỗi khoảng tìm kiếm với $p$, và họ giảm thời gian của một lần tìm kiếm xuống $O(m + \log n)$ [@manber1993]. Nhân đôi tiền tố không phải là phương pháp xây dựng nhanh nhất. Mảng hậu tố có thể được dựng trong $O(n)$ bước cho một từ trên các số nguyên $\{1, \dots, n\}$ [@karkkainen2006]. Phương pháp đó sắp xếp các hậu tố tại các vị trí $i \not\equiv 0 \pmod 3$ bằng đệ quy trên một từ có độ dài bằng hai phần ba, rồi trộn các hậu tố còn lại vào. Thư viện chuẩn của Go cung cấp một chỉ mục cùng loại, trong gói `index/suffixarray`.

::: check chk:str-suffix-array
1. Cho mảng hậu tố của abaab.
2. Chạy các vòng của @alg:str-suffix-array trên aaaa. Nó cần bao nhiêu vòng?
3. Tìm an trong banana bằng @alg:str-sa-search. Hai phép tìm kiếm trả về khối nào?
:::
