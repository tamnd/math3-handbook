---
title: "Các bài toán NP-khó"
source: content/C6-signal-processing/09-sparse-representations/10-sprs-link-d12.md
source_hash: "544ecf27"
translator: agent
reviewed_by: ""
---

Ta diễn đạt lại @sec:sprs-hardness bằng ngôn ngữ của D12.

## Nghiệm thưa và tính NP-khó {#sec:sprs-d12-link link=D12}

Xét bài toán quyết định *nghiệm thưa*. Đầu vào là một ma trận $B$ và một vectơ $y$ có các phần tử nguyên, cùng một số $k$. Câu hỏi là $Bx = y$ có một nghiệm hữu tỉ $x$ với $\lVert x \rVert_0 \le k$ hay không.

@prop:sprs-exact-cover là một [[polynomial-time-reduction|phép quy dẫn thời gian đa thức]] (@def:npc-reduction) từ bài toán phủ đúng một lần bằng các bộ ba. Ánh xạ này gửi một tập gồm $3q$ phần tử và một danh sách gồm $N$ bộ ba đến ma trận $B$, vectơ $\mathbf{1}$ và $k = q$. Nó viết ra $3qN$ phần tử, nên nó chạy trong thời gian đa thức.

Phủ đúng một lần bằng các bộ ba là [[np-complete|NP-đầy đủ]] (@def:npc-complete). Nó chứa bài toán *cặp ghép ba chiều*, trong đó mỗi bộ ba lấy một phần tử từ mỗi tập trong ba tập rời nhau gồm $q$ phần tử. Bài toán đó là một trong $21$ bài toán của danh sách Karp [@karp1972], mà D12 mô tả trong @sec:ckl-karp. Vậy *nghiệm thưa* là [[np-hard|NP-khó]].

Nó cũng thuộc NP. Một chứng chỉ là một tập $S$ gồm $k$ cột. Phép khử Gauss quyết định trong thời gian đa thức xem $B_S u = y$ có nghiệm hay không, vì các số trong phép khử là thương của các định thức con và không trở nên quá dài. Vậy bài toán là NP-đầy đủ.

Natarajan chứng minh độ khó ở dạng có sai số: tìm $\lVert x \rVert_0$ nhỏ nhất với $\lVert Bx - y \rVert \le \varepsilon$ [@natarajan1995]. Nếu P $\ne$ NP, không phương pháp thời gian đa thức nào giải được bài toán cho mọi đầu vào. Điều này không mâu thuẫn với @thm:sprs-pursuit và @thm:sprs-basis-pursuit. Chúng cần một từ điển có độ kết hợp nhỏ. Với ma trận $B$, hai bộ ba có hai phần tử chung cho hai cột có tích vô hướng $\frac23$ sau khi chuẩn hóa, nên $\frac12(1 + \frac1\mu) \le \frac54$.

::: check chk:sprs-link-d12
1. Ảnh của danh sách $\{1,2,3\}, \{3,4,5\}, \{4,5,6\}$ qua phép quy dẫn là gì?
2. Vì sao phép quy dẫn không chứng tỏ điều gì với $k$ cố định, chẳng hạn $k = 3$?
3. Hai bộ ba bất kỳ của một danh sách có chung nhiều nhất một phần tử, và có hai bộ ba có chung đúng một phần tử. $\mu$ của ma trận đã chuẩn hóa là gì, và các định lý áp dụng được đến $k$ nào?
:::
