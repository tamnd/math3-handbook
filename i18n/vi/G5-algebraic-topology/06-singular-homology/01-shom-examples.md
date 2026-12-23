---
title: "Đếm các lỗ"
source: content/G5-algebraic-topology/06-singular-homology/01-shom-examples.md
source_hash: "a1df90a2"
translator: agent
reviewed_by: ""
---

Euler nhận thấy rằng mỗi khối đa diện lồi có $V$ đỉnh, $E$ cạnh và $F$ mặt thỏa mãn $V - E + F = 2$. Trên một mặt xuyến được cắt thành các mặt, cùng phép đếm đó cho $0$. Mục này tìm lý do, và tìm thấy nó ở những đường cong đóng trên mặt là biên và những đường cong không là biên.

## Phép đếm của Euler

Hình lập phương có $8$ đỉnh, $12$ cạnh và $6$ mặt, và $8 - 12 + 6 = 2$. Tứ diện có $4 - 6 + 4 = 2$, và bát diện có $6 - 12 + 8 = 2$. Mỗi mặt này là một mặt cầu, được cắt thành các đa giác.

Chương 5 đã cắt mặt xuyến thành $14$ tam giác với $7$ đỉnh và $21$ cạnh (@fig:cw-triangulation). Ở đây $7 - 21 + 14 = 0$. Hình vuông với từ $a b a^{-1} b^{-1}$ cho mặt xuyến với một đỉnh, hai cạnh và một mặt, và một lần nữa $1 - 2 + 1 = 0$. Vậy phép đếm không phụ thuộc vào cách cắt. Nó phụ thuộc vào mặt, và một lỗ làm nó thay đổi $2$.

Phép đếm cũng thay đổi khi ta thêm một đỉnh vào giữa một cạnh, nhưng chỉ theo một cách tự triệt tiêu. Đỉnh mới cộng $1$ vào $V$, và cạnh trở thành hai cạnh, điều này cộng $1$ vào $E$. Một cạnh mới cắt ngang một mặt cộng $1$ vào $E$ và cắt mặt đó làm hai, điều này cộng $1$ vào $F$. Phép đếm của Euler vẫn giữ nguyên qua mỗi bước như vậy. Đây là một phép kiểm tra, không phải một chứng minh: hai cách cắt một mặt không nhất thiết có một phép làm mịn chung bằng các bước này theo một cách hiển nhiên. Mục 6.7 đưa ra lý do theo ngôn ngữ đồng điều.

## Các đường cong là biên

Trên một mặt cầu, mỗi đường cong đóng không tự cắt chia mặt thành hai mảnh, và nó là mép của mỗi mảnh. Trên mặt xuyến điều này không còn đúng. Đường cong $z_2$ của @fig:shom-opening đi quanh ống một lần. Nếu ta cắt mặt xuyến dọc theo nó, ta được một cái ống, và ống thì liên thông. Vậy $z_2$ không là mép của mảnh nào của mặt. Đường cong nhỏ $z_1$ của cùng hình đó là mép của một cái đĩa.

Riemann dùng những đường cong như vậy để đo các mặt. Ông đếm số nhát cắt mà một mặt cho phép trước khi nó rời ra thành nhiều mảnh. Nhát cắt đầu tiên trên một mặt đóng là một đường cong đóng, và mỗi nhát cắt sau đó chạy từ một mép tới một mép. Mặt cầu không cho phép nhát cắt nào. Mặt xuyến cho phép hai: nhát cắt quanh ống để lại một cái ống, và một nhát cắt dọc theo ống từ đường tròn mép này tới đường tròn mép kia để lại một hình vuông. Riemann gọi một mặt cho phép $n$ nhát cắt là liên thông $(n+1)$ lần, nên mặt xuyến là liên thông ba lần.

## Xích và chu trình

Poincaré biến phép đếm thành đại số. Hãy viết mặt xuyến dưới dạng hình vuông của @fig:shom-torus-delta, với một đỉnh $v$, ba cạnh $a$, $b$ và $c$, và hai tam giác $\sigma$ và $\tau$. Mỗi cạnh có một mũi tên, và mỗi tam giác có một thứ tự trên các đỉnh của nó. Một xích $1$ chiều là một tổng hình thức $x a + y b + z c$ với các hệ số nguyên. Biên của một cạnh là điểm cuối trừ điểm đầu của nó, nên ở đây mỗi cạnh có biên $v - v = 0$.

Biên của một tam giác là tổng ba cạnh của nó, mỗi cạnh mang dấu $+1$ nếu mũi tên của nó khớp với thứ tự của tam giác và $-1$ nếu không. Mục 6.3 tính được
$$ \partial \sigma = a + b - c , \qquad \partial \tau = a + b - c . $$
Vậy xích $\sigma - \tau$ có biên $0$. Hai tam giác của nó là toàn bộ mặt xuyến, và hai bản sao của mỗi cạnh triệt tiêu nhau. Một xích $1$ chiều có biên $0$ là một chu trình, và biên của một xích $2$ chiều là một biên. Cạnh $a$ là một chu trình, vì hai đầu của nó đều là đỉnh $v$. Nó không phải là một biên, vì mỗi biên $m \, \partial \sigma + n \, \partial \tau$ có các hệ số tại $a$ và $b$ bằng nhau.

Thương của nhóm các chu trình theo nhóm các biên là
$$ \frac{\mathbb{Z} a \oplus \mathbb{Z} b \oplus \mathbb{Z} c}{\mathbb{Z} (a + b - c)} \cong \mathbb{Z}^2 , $$
với các lớp của $a$ và $b$ làm một cơ sở. Đây là nhóm $H_1(T^2)$. Hạng $2$ của nó đếm hai đường cong độc lập không là biên của gì cả: đường cong quanh ống và đường cong đi qua lỗ. Ở chiều $2$, các chu trình là các bội của $\sigma - \tau$, và không có biên nào, nên $H_2(T^2) \cong \mathbb{Z}$. Ở chiều $0$, mỗi đỉnh là một chu trình và không có gì là biên, nên $H_0(T^2) \cong \mathbb{Z}$.

Giờ $V - E + F = 1 - 3 + 2 = 0$ và $1 - 2 + 1 = 0$, trong đó tổng thứ hai là $\operatorname{rank} H_0 - \operatorname{rank} H_1 + \operatorname{rank} H_2$. Mục 6.7 chứng minh rằng hai tổng này luôn bằng nhau. Điều đó giải thích phép đếm của Euler: nó là một tổng đan dấu các hạng của các nhóm đồng điều, và các hạng này phụ thuộc vào không gian, không phụ thuộc vào cách cắt.

## Đồ thị

Với một đồ thị, đồng điều là một phép đếm các chu trình độc lập. Lấy đồ thị theta, với hai đỉnh $u$ và $w$ và ba cạnh $e_1$, $e_2$, $e_3$, mỗi cạnh đi từ $u$ tới $w$. Xích $1$ chiều $x_1 e_1 + x_2 e_2 + x_3 e_3$ có biên $(x_1 + x_2 + x_3)(w - u)$. Vậy các chu trình là các xích có $x_1 + x_2 + x_3 = 0$, một nhóm tự do với cơ sở $e_1 - e_2$ và $e_2 - e_3$. Một đồ thị không có ô $2$ chiều nào, nên không có biên nào ở chiều $1$, và $H_1 \cong \mathbb{Z}^2$. Hai chu trình cơ sở là hai vòng của đồ thị theta, đồ thị này tương đương đồng luân với hình số tám.

Với mỗi đồ thị hữu hạn liên thông, các chu trình tạo thành một nhóm tự do hạng $E - V + 1$. Đây là số cạnh nằm ngoài một cây tối đại, và cũng là hạng của nhóm tự do $\pi_1$ của đồ thị (@thm:svk-graph-free). Nhóm $H_1$ là abel hóa $\mathbb{Z}^{E - V + 1}$ của nhóm tự do này. Mục 6.6 chứng minh hệ thức này cho mỗi không gian liên thông đường.

## Kế hoạch

Đồng điều đếm các lỗ ở mỗi số chiều. Nhóm $H_0$ đếm các mảnh của không gian, $H_1$ đếm các đường cong đóng không là biên của gì cả, và $H_2$ đếm các mặt đóng bên trong không gian không là biên của gì cả. Phần còn lại của chương làm điều này trở nên chính xác theo hai cách. Đồng điều đơn hình làm việc với một cách cắt cố định không gian thành các đơn hình, và nó cho một phép tính hữu hạn. Đồng điều kỳ dị làm việc với mọi ánh xạ từ các đơn hình vào không gian. Theo định nghĩa, nó là một bất biến của không gian, nhưng nó vô hạn. Chương 7 chứng minh rằng hai lý thuyết này trùng nhau.

::: check chk:shom-examples
1. Hãy tính $V - E + F$ cho khối hai mươi mặt đều, với $12$ đỉnh, $30$ cạnh và $20$ mặt.
2. Trên mặt xuyến của mục này, $a + b$ có phải là một biên không? $a + b - c$ có phải là một biên không?
3. Một đồ thị liên thông có $10$ đỉnh và $14$ cạnh. Hạng của nhóm các chu trình $1$ chiều của nó bằng bao nhiêu?
:::
