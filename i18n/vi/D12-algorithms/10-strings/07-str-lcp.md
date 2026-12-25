---
title: "Mảng lcp"
source: content/D12-algorithms/10-strings/07-str-lcp.md
source_hash: "d1b84d04"
translator: agent
reviewed_by: ""
---

## Tiền tố chung dài nhất

Các hậu tố đứng cạnh nhau trong mảng hậu tố có chung những tiền tố dài. Với hai từ $u$ và $v$, cho $\operatorname{lcp}(u, v)$ là độ dài tiền tố chung dài nhất của chúng.

::: definition def:str-lcp (Mảng lcp)
Cho $\mathrm{sa}$ là mảng hậu tố của một từ $s$ có độ dài $n$. **Mảng lcp** của $s$ được cho bởi $\mathrm{lcp}[0] = 0$ và
$$ \mathrm{lcp}[i] = \operatorname{lcp}\bigl(s[\mathrm{sa}[i-1]:], \, s[\mathrm{sa}[i]:]\bigr) \quad \text{với } 1 \le i < n . $$
:::

::: lean def:str-lcp
:::

Với banana, mảng là $(0, 1, 3, 0, 0, 2)$, như trong @fig:str-suffix-array. Phần tử lớn nhất, 3, thuộc về ana và anana, và ana là từ con dài nhất của banana xuất hiện hai lần. Điều này đúng trong trường hợp tổng quát. Một từ con xuất hiện tại hai vị trí $i$ và $j$ là một tiền tố chung của $s[i:]$ và $s[j:]$. Mọi hậu tố nằm giữa hai hậu tố này theo thứ tự đã sắp xếp đều có chung tiền tố đó, nên hai hậu tố đứng cạnh nhau cũng có chung nó. Vậy từ con lặp lại dài nhất của $s$ có độ dài $\max_i \mathrm{lcp}[i]$, và nó bắt đầu tại $\mathrm{sa}[i]$ với một $i$ mà tại đó giá trị lớn nhất đạt được.

So sánh các hậu tố đứng cạnh nhau từng chữ cái một mất $O(n^2)$ bước trong trường hợp xấu nhất, như với $s = a^n$. Phương pháp tiếp theo mất $O(n)$ bước. Nó thăm các hậu tố theo thứ tự của văn bản, $s[0:], s[1:], \dots$, chứ không theo thứ tự của mảng.

## Phương pháp của Kasai và các cộng sự

Với mỗi vị trí $i$ có $\mathrm{rank}[i] > 0$, cho $h(i) = \mathrm{lcp}[\mathrm{rank}[i]]$. Đây là lcp của hậu tố $s[i:]$ với hậu tố đứng ngay trước nó theo thứ tự đã sắp xếp. Đặt $h(i) = 0$ khi $\mathrm{rank}[i] = 0$.

::: theorem thm:str-kasai (lcp giảm nhiều nhất một) {lean="none: thư viện này có mảng lcp, nhưng không có cận rằng lcp giảm nhiều nhất một dọc theo văn bản"}
Với $0 \le i < n - 1$, $h(i + 1) \ge h(i) - 1$. Vậy @alg:str-kasai dưới đây tính mảng lcp với nhiều nhất $3n$ phép so sánh chữ cái, trong $O(n)$ bước.
:::

::: proof
Nếu $h(i) \le 1$ thì không có gì để chứng minh. Cho $h(i) = h \ge 2$, và cho $s[j:]$ là hậu tố đứng ngay trước $s[i:]$ theo thứ tự đã sắp xếp. Hai hậu tố có chung $h$ chữ cái đầu, và $s[j:] < s[i:]$. Bỏ chữ cái đầu của mỗi hậu tố. Khi đó $s[j+1:] < s[i+1:]$, và hai hậu tố này có chung $h - 1$ chữ cái đầu. Mọi hậu tố $v$ có $s[j+1:] \le v < s[i+1:]$ cũng bắt đầu bằng $h - 1$ chữ cái này. Điều này đúng nói riêng với hậu tố đứng ngay trước $s[i+1:]$, nên $h(i + 1) \ge h - 1$.

Với chi phí, xét @alg:str-kasai. Khi dòng 4 bắt đầu với $i$, giá trị của $h$ nhiều nhất là $h(i)$, theo phần thứ nhất. Vậy $h$ chữ cái đầu của hai hậu tố khớp, và dòng 4 kết thúc với $h = h(i)$. Dòng 5 làm $h$ giảm nhiều nhất 1 với mỗi $i$. Việc đặt lại ở dòng 3 không làm giảm gì: ở đó $h(i) = 0$, nên $h(i - 1) \le 1$ và $h$ đã bằng 0. Vậy tổng cộng $h$ giảm nhiều nhất $n$ lần, và nó không bao giờ vượt quá $n$. Mỗi phép so sánh khớp làm $h$ tăng 1, nên có nhiều nhất $2n$ phép như vậy, và mỗi $i$ thực hiện nhiều nhất một phép so sánh thất bại.
:::

::: algorithm alg:str-kasai (Mảng lcp trong thời gian tuyến tính)
Đầu vào: một từ $s$ có độ dài $n$ và mảng hậu tố $\mathrm{sa}$ của nó.

1. tính $\mathrm{rank}$ từ $\mathrm{sa}$, và đặt $h = 0$
2. với $i = 0, 1, \dots, n - 1$:
3. $\quad$ nếu $\mathrm{rank}[i] = 0$: đặt $h = 0$ và chuyển sang $i$ tiếp theo
4. $\quad$ cho $j = \mathrm{sa}[\mathrm{rank}[i] - 1]$; chừng nào $s_{i+h} = s_{j+h}$, với cả hai vị trí nằm trong $s$: đặt $h = h + 1$
5. $\quad$ đặt $\mathrm{lcp}[\mathrm{rank}[i]] = h$, và nếu $h > 0$ thì đặt $h = h - 1$
:::

```go file=examples/D12/strings/suffix.go region=kasai
h := 0
for i := 0; i < n; i++ { // the suffixes in the order of the text
    if rank[i] == 0 {
        h = 0
        continue
    }
    j := sa[rank[i]-1] // the suffix directly before s[i:] in the array
    for i+h < n && j+h < n && s[i+h] == s[j+h] {
        h++
    }
    lcp[rank[i]] = h
    if h > 0 {
        h-- // the lcp drops by at most one
    }
}
```

Phép kiểm thử Go so sánh kết quả với một phép tính trực tiếp trên các từ ngẫu nhiên.

## Các xâu con phân biệt

Mảng lcp đếm các từ con phân biệt của một từ. Phép đếm vét cạn đặt cả $n(n + 1)/2$ từ con vào một tập hợp.

::: proposition prop:str-distinct-substrings (Các xâu con phân biệt) {lean="none: chứng minh cần một song ánh giữa các xâu con phân biệt và các tiền tố của các hậu tố dài hơn lcp, và chứng minh này dài"}
Một từ $s$ có độ dài $n$ có đúng $n(n + 1)/2 - \sum_{i} \mathrm{lcp}[i]$ từ con khác rỗng phân biệt.
:::

::: proof
Mỗi từ con khác rỗng là một tiền tố khác rỗng của một hậu tố. Đi qua các hậu tố theo thứ tự đã sắp xếp, và đếm các tiền tố của mỗi hậu tố chưa xuất hiện như tiền tố của một hậu tố trước đó. Các tiền tố của $s[\mathrm{sa}[i]:]$ có độ dài nhiều nhất $\mathrm{lcp}[i]$ đã xuất hiện trước đó, như các tiền tố của $s[\mathrm{sa}[i - 1]:]$. Một tiền tố $x$ dài hơn thì chưa. Nếu $x$ là một tiền tố của một hậu tố $v$ trước đó, thì mọi hậu tố giữa $v$ và $s[\mathrm{sa}[i]:]$ sẽ bắt đầu bằng $x$, kể cả hậu tố tại $i - 1$. Vậy hậu tố tại $i$ thêm $(n - \mathrm{sa}[i]) - \mathrm{lcp}[i]$ từ con mới. Các độ dài $n - \mathrm{sa}[i]$ có tổng là $n(n + 1)/2$.
:::

Với banana, điều này cho $21 - 6 = 15$ từ con phân biệt. Hàm Go `DistinctSubstrings` tính số đếm này trong $O(n \log n)$ bước, và phép kiểm thử so sánh nó với một tập hợp mọi từ con.

## Cây hậu tố

Vẽ các hậu tố đã sắp xếp như các đường đi từ một gốc. Các hậu tố có một tiền tố chung dùng chung đường đi của tiền tố đó và tách ra ở chỗ chúng khác nhau. Sau đó thay mỗi chuỗi các nút có một con bằng một cạnh mang một từ. Nếu không hậu tố nào là tiền tố của hậu tố khác, kết quả là **cây hậu tố** của $s$. Để bảo đảm điều này, người ta thêm vào cuối một chữ cái mới $\#$ không xuất hiện ở đâu trong $s$. Cây có $n + 1$ lá, một lá cho mỗi hậu tố của $s\#$, và mỗi nút trong có ít nhất hai con, nên có nhiều nhất $n$ nút trong. Một cạnh lưu từ của nó dưới dạng hai vị trí trong $s$, nên cây chiếm bộ nhớ $O(n)$.

Hai cấu trúc này mang cùng một thông tin. Các lá của cây hậu tố, đọc từ trái sang phải với các con của mỗi nút theo thứ tự các chữ cái đầu của chúng, cho mảng hậu tố. lcp của hai lá cạnh nhau là độ dài của từ trên đường đi tới tổ tiên chung thấp nhất của chúng. Ngược lại, một lượt quét mảng hậu tố với một ngăn xếp dựng cây hậu tố từ $\mathrm{sa}$ và $\mathrm{lcp}$ trong $O(n)$ bước. Weiner dựng cây trong thời gian tuyến tính năm 1973 [@weiner1973]. Mảng hậu tố cần ít bộ nhớ hơn, và cùng với mảng lcp của nó, nó làm được phần lớn công việc của cây.

::: check chk:str-lcp
1. Tính mảng lcp của abaab từ mảng hậu tố của nó, và từ con lặp lại dài nhất của nó.
2. $a^n$ có bao nhiêu từ con khác rỗng phân biệt? Kiểm tra công thức của @prop:str-distinct-substrings.
3. Trong chứng minh của @thm:str-kasai, tại sao lập luận cần $h(i)$ ít nhất là 2? Điều gì xảy ra khi $h(i) = 1$?
:::
