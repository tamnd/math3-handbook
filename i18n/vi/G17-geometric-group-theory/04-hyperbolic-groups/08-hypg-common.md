---
title: "Các nhóm này có thường gặp không?"
source: content/G17-geometric-group-theory/04-hyperbolic-groups/08-hypg-common.md
source_hash: "4bd31cc9"
translator: agent
reviewed_by: ""
---

## Một phức hữu hạn cho nhóm

::: definition def:hypg-rips (Phức Rips)
Cho $Y$ là một không gian mêtric và $r > 0$. **Phức Rips** $P_r(Y)$ là phức đơn hình với tập đỉnh $Y$, trong đó một tập con hữu hạn khác rỗng của $Y$ là một đơn hình nếu đường kính của nó không quá $r$.
:::

Với $\mathbb{Z}^2$ và $r = 1$, đó là lưới ô vuông, với một lỗ trong mỗi hình vuông. Trong một nhóm hyperbolic, mỗi $r$ đủ lớn lấp mọi lỗ ở mọi số chiều.

::: theorem thm:hypg-rips (Phức Rips co rút được)
Cho $G$ là $\delta$-hyperbolic đối với một tập phần tử sinh hữu hạn, và cho $r \geq 4\delta + 2$. Khi đó $P_r(G)$ co rút được.
:::

::: proof
Cho $h$ là số nguyên lớn nhất với $h \leq \frac r2$. Khi đó $h \geq 1$ và $h > \frac r2 - 1 \geq 2\delta$. Cho $Q_n$ là phức con gồm mọi đơn hình có các đỉnh trong $B(n)$. Khi đó $Q_h$ là một đơn hình cùng với các mặt của nó.

*Một phép đẩy về phía $1$.* Cho $n > h$. Với mỗi $v \in G$ có $|v| = n$, chọn một đường trắc địa từ $1$ đến $v$, và cho $v'$ là đỉnh trên đó với $d(v, v') = h$. Ta khẳng định: nếu $u \in B(n)$ và $d(u, v) \leq r$, thì $d(u, v') \leq r$. Điểm $v'$ cách một điểm $w$ của $[u, v]$ hoặc $[1, u]$ không quá $\delta$. Trong trường hợp thứ nhất, $d(v, w) \geq h - \delta$ và $d(u, v') \leq r - (h - \delta) + \delta \leq r$. Trong trường hợp thứ hai, $|w| \geq n - h - \delta$, và $d(u, v') \leq n - (n - h - \delta) + \delta = h + 2\delta \leq \frac r2 + 2\delta \leq r$.

Cho $\varphi$ ánh xạ mỗi $v$ có $|v| = n$ đến $v'$ và mỗi đỉnh của $Q_{n-1}$ đến chính nó. Cho $\sigma$ là một đơn hình của $Q_n$. Theo khẳng định trên, dùng một hoặc hai lần, hai đỉnh bất kỳ trong $\sigma \cup \varphi(\sigma)$ có khoảng cách không quá $r$. Vậy $\sigma \cup \varphi(\sigma)$ là một đơn hình. Do đó $\varphi$ là một ánh xạ đơn hình. Các đoạn thẳng từ $x$ đến $\varphi(x)$ cho một đồng luân $\Phi_n$ trong $Q_n$ từ ánh xạ đồng nhất đến một ánh xạ $Q_n \to Q_{n-1}$. Nó cố định các điểm của $Q_{n-1}$.

*Vô hạn phép đẩy.* Định nghĩa $H \colon P_r(G) \times [0, 1] \to P_r(G)$ như sau. Một điểm của $Q_n$ với $n > h$ đứng yên khi $0 \leq t \leq 2^{-n}$. Với $m = n, n - 1, \dots, h + 1$, điểm đó di chuyển theo $\Phi_m$ trong thời gian từ $2^{-m}$ đến $2^{-m+1}$. Từ thời điểm $2^{-h}$ trở đi, nó đứng yên trong $Q_h$. Nếu thay $n$ bằng $n + 1$ thì ta được cùng một chuyển động, nên $H$ được định nghĩa tốt. Ánh xạ này liên tục trên mỗi $Q_n \times [0, 1]$, nên nó liên tục trên toàn bộ miền xác định, theo @lem:cw-topology và @lem:htpy-quotient-product. Tại thời điểm $1$, mọi điểm nằm trong đơn hình $Q_h$, và đơn hình này co rút được.
:::

::: corollary cor:hypg-finite-complex (Các nhóm hyperbolic không xoắn)
Cho $G$ là một nhóm hyperbolic trong đó chỉ có $1$ có cấp hữu hạn. Khi đó có một phức CW hữu hạn có nhóm cơ bản $G$ và phủ phổ dụng co rút được.
:::

::: proof
Nhóm $G$ tác động lên $P = P_r(G)$ bằng phép nhân bên trái. Nếu $g$ cố định một điểm trong phần trong của một đơn hình $\sigma$, thì $g$ hoán vị hữu hạn đỉnh của $\sigma$. Vậy một lũy thừa $g^k$ nào đó với $k \geq 1$ cố định một đỉnh $y$. Từ $g^ky = y$ ta được $g^k = 1$, nên $g = 1$. Vậy tác động này tự do.

Trong phép chia trọng tâm của $P$, không có cạnh nào nối trọng tâm của hai đơn hình cùng số chiều. Vậy với $g \neq 1$, các sao mở của một đỉnh $b$ và của $gb \neq b$ rời nhau. Các sao này phủ $P$, nên đây là một tác động phủ (@def:covr-action). Theo @thm:covr-orbit, thương $P/G$ có phủ phổ dụng $P$ và nhóm cơ bản $G$. Mỗi đơn hình có thể được đưa đến một đơn hình chứa đỉnh $1$, và chỉ có hữu hạn đơn hình như vậy. Vậy $P/G$ là một phức CW hữu hạn.
:::

Nếu nhóm có xoắn thì tác động có các điểm cố định. Thật vậy, nếu $g$ có cấp hữu hạn và $r$ đủ lớn, thì $\langle g \rangle$ là một đơn hình, và $g$ cố định trọng tâm của nó.

## Nhiều từ quan hệ, ít từ quan hệ

Các kết quả tiếp theo được phát biểu mà không có chứng minh, và ta không dùng chúng.

*Giản ước nhỏ.* Cho $R$ là một tập hữu hạn các từ rút gọn vòng quanh. Một mảnh là một phần đầu chung của hai từ khác nhau của $R^{\pm}$. Nếu mỗi mảnh của mỗi $r \in R^{\pm}$ có ít hơn $\frac16 \ell(r)$ chữ cái, thì $\langle S \mid R \rangle$ là một phép trình bày Dehn, và nhóm này là nhóm hyperbolic [@ollivier2005, Section I.1]. Với nhóm mặt giống $g$, mỗi mảnh có một chữ cái, và từ quan hệ có $4g \geq 8$ chữ cái.

*Các nhóm ngẫu nhiên.* Cố định $m \geq 2$ phần tử sinh và một mật độ $0 < d < 1$. Với một độ dài $\ell$, chọn $(2m - 1)^{d\ell}$ từ quan hệ một cách độc lập và với xác suất đều trong các từ rút gọn có độ dài $\ell$. Đó là một nhóm ngẫu nhiên có mật độ $d$. Một tính chất đúng với xác suất cao nếu xác suất của nó dần tới $1$ khi $\ell \to \infty$. Định lý của Gromov [@ollivier2005, Section I.2] nói rằng các điều sau đúng với xác suất cao:

- nếu $d < \frac12$ thì nhóm này vô hạn, hyperbolic và không xoắn;
- nếu $d > \frac12$ thì nhóm này có một hoặc hai phần tử.

@fig:hypg-density cho thấy thêm một số định lý. Với $d < \frac15$, phép trình bày với các từ quan hệ được chọn là một phép trình bày Dehn, và với $d > \frac15$ thì không phải. Với $d > \frac13$ và các độ dài $\ell$ là bội của $3$, nhóm này có tính chất (T), được định nghĩa trong Chương 8 [@zuk2003; @kotowski2013]. Vậy trong mô hình này, hầu hết các nhóm là nhóm hyperbolic.

::: figure fig:hypg-density {fig=g17-hypg-density width=1.0}
Các tính chất đúng với xác suất cao của một nhóm ngẫu nhiên có mật độ $d$. Mỗi thanh phủ các mật độ của một định lý. Thanh của tính chất (T) là cho các độ dài là bội của $3$.
:::

*Các thương hữu hạn.* Các nhóm tự do là hữu hạn thặng dư (Mục 1.8). Có phải mọi nhóm hyperbolic đều hữu hạn thặng dư không? Câu hỏi này đã mở hơn ba mươi năm. Ba bản thảo năm 2026 khẳng định câu trả lời là không. Vào tháng 9, OpenAI đưa ra một nhóm hyperbolic không xoắn mà không hữu hạn thặng dư [@openai2026e]. Vào tháng 10, Sandhu và Thom dựa trên kết quả đó và cho một nhóm khác với một tính chất mạnh hơn [@sandhuthom2026]. Vào tháng 12, Lee và Miasnikov tìm ra các nhóm hyperbolic không hữu hạn thặng dư bằng một mô hình mới của nhóm ngẫu nhiên [@leemiasnikov2026]. Các bản thảo này chưa được bình duyệt, và ta chưa kiểm tra các chứng minh.

::: check chk:hypg-common
1. Với $G = \mathbb{Z}$ và phần tử sinh $1$, $P_1(G)$ là gì? Số chiều của $P_r(G)$ với một số nguyên $r$ là bao nhiêu?
2. Mô hình chọn bao nhiêu từ quan hệ với $m = 2$, $\ell = 10$ và $d = \frac12$? Có bao nhiêu từ rút gọn có độ dài $10$?
:::
