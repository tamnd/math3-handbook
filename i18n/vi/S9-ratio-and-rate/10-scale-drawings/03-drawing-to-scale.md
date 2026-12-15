---
title: "Vẽ theo tỉ lệ"
source: content/S9-ratio-and-rate/10-scale-drawings/03-drawing-to-scale.md
source_hash: "784988f1"
translator: agent
reviewed_by: ""
---

Một hình vẽ theo tỉ lệ có thể nhỏ hơn vật thật, như một bản đồ, hoặc lớn hơn, như hình vẽ một con côn trùng trong một cuốn sách. Trong cả hai trường hợp mọi độ dài đều được nhân với cùng một số. Số đó có một cái tên.

## Hệ số phóng

::: definition def:scl-factor (Hệ số phóng) {lean="none: school name for the factor of a similarity; the propositions state the facts about lengths"}
**Hệ số phóng** từ một hình đến một bản sao là số $k$ nhân với mọi độ dài của hình để cho độ dài trên bản sao. Bản sao là một bản phóng to khi $k$ lớn hơn 1, và một bản thu nhỏ khi $k$ nhỏ hơn 1.
:::

Một tỉ lệ $1 : n$ đi từ vật thật đến hình vẽ với hệ số phóng $\tfrac{1}{n}$. Sơ đồ tỉ lệ $1 : 50$ của Mai là một bản thu nhỏ với hệ số phóng $\tfrac{1}{50} = 0.02$. Một hình vẽ con kiến tỉ lệ $5 : 1$ là một bản phóng to với hệ số phóng 5. @fig:scl-factor cho thấy một hình trên một lưới cùng với một bản phóng to và một bản thu nhỏ của nó.

::: figure fig:scl-factor {fig=s9-scl-factor width=1}
Một hình chữ L (ở giữa), bản phóng to của nó với hệ số phóng 2 (bên trái), và bản thu nhỏ của nó với hệ số phóng $\tfrac{1}{2}$ (bên phải). Mọi độ dài của bản sao bằng độ dài của hình nhân với hệ số phóng. Các góc giữ nguyên, nên các bản sao có cùng hình dạng.
:::

Các bản sao có cùng hình dạng với hình ban đầu. Các góc vẫn vuông, và mọi độ dài thay đổi theo cùng một hệ số. Một bản sao mà ở đó một độ dài được gấp đôi còn một độ dài khác thì không sẽ trông bị kéo giãn, và nó không phải là một hình vẽ theo tỉ lệ.

::: proposition prop:scl-factor-back (Đi ngược lại)
Một bản sao được làm từ một hình với hệ số phóng $k$, và $k$ lớn hơn 0. Khi đó hình ban đầu là một bản sao của bản sao, với hệ số phóng $\tfrac{1}{k}$.
:::

::: proof
Mỗi độ dài $\ell$ của hình có độ dài $k \times \ell$ trên bản sao. Vậy mỗi độ dài của hình bằng một độ dài của bản sao nhân với $\tfrac{1}{k}$: $\tfrac{1}{k} \times (k \times \ell) = \ell$.
:::

## Vẽ một hình

Để vẽ một vật theo tỉ lệ, hãy đo các độ dài thật, chọn một tỉ lệ, tìm mỗi độ dài trên hình vẽ, rồi vẽ nó. @fig:scl-plan cho thấy một sơ đồ lớp học.

::: figure fig:scl-plan {fig=s9-scl-plan width=1}
Sơ đồ một lớp học 9 m và 6 m, với một cửa ra vào rộng 1 m và một cái bảng dài 3 m, theo tỉ lệ $1 : 100$. Mỗi độ dài thật tính bằng mét trở thành cùng số đó tính bằng xăng-ti-mét: 9 cm và 6 cm, một cửa ra vào 1 cm và một cái bảng 3 cm.
:::

::: example ex:scl-classroom (Sơ đồ một lớp học)
Một lớp học dài 9 m và rộng 6 m. Hãy vẽ một sơ đồ tỉ lệ $1 : 100$.

1 cm trên sơ đồ là 100 cm, tức là 1 m. Vậy trên sơ đồ căn phòng có kích thước 9 cm và 6 cm. Cửa ra vào 1 m là 1 cm, và cái bảng 3 m là 3 cm. Với tỉ lệ $1 : 100$, một độ dài tính bằng mét trở thành cùng số đó tính bằng xăng-ti-mét.
:::

## Chọn một tỉ lệ

Một tỉ lệ tốt làm cho hình vẽ lớn nhất mà tờ giấy cho phép, và làm cho các phép tính dễ. Các tỉ lệ $1 : 10$, $1 : 20$, $1 : 50$, $1 : 100$ và $1 : 200$ hay được dùng, vì nhân và chia cho các số này thì dễ.

::: example ex:scl-fit (Một khu vườn trên một trang giấy)
Một khu vườn dài 12 m và rộng 8 m. Leo có một trang giấy với một khoảng trống 20 cm và 15 cm cho sơ đồ. Những tỉ lệ nào trong các tỉ lệ $1 : 50$, $1 : 100$ và $1 : 200$ vừa, và tỉ lệ nào tốt nhất?

Với tỉ lệ $1 : 50$, khu vườn có kích thước $1200 \div 50 = 24$ cm và $800 \div 50 = 16$ cm. Như thế là quá dài so với 20 cm. Với tỉ lệ $1 : 100$, nó có kích thước 12 cm và 8 cm. Kích thước này vừa. Với tỉ lệ $1 : 200$, nó có kích thước 6 cm và 4 cm. Kích thước này cũng vừa, nhưng nhỏ. Tỉ lệ $1 : 100$ là tốt nhất. @fig:scl-fit cho thấy ba kích thước.
:::

::: figure fig:scl-fit {fig=s9-scl-fit width=1}
Một khu vườn 12 m và 8 m theo ba tỉ lệ, trong một khoảng trống 20 cm và 15 cm. Với tỉ lệ $1 : 50$ nó có kích thước 24 cm và 16 cm và không vừa. Với tỉ lệ $1 : 100$ nó có kích thước 12 cm và 8 cm. Với tỉ lệ $1 : 200$ nó có kích thước 6 cm và 4 cm.
:::

::: example ex:scl-model (Một mô hình ô tô)
Một mô hình ô tô được làm theo tỉ lệ $1 : 43$. Mô hình dài 10 cm. Chiếc ô tô thật dài bao nhiêu? Chiếc ô tô thật rộng 1.72 m. Mô hình rộng bao nhiêu?

Chiếc ô tô thật dài $43 \times 10 = 430$ cm, tức là 4.3 m. Mô hình rộng $172 \div 43 = 4$ cm.
:::

::: pitfall pit:scl-add-not-multiply (Hãy nhân, đừng cộng)
Leo phóng to một hình chữ nhật 2 cm và 5 cm. Bạn ấy cộng 3 cm vào mỗi cạnh và được 5 cm và 8 cm. Nhưng hình chữ nhật mới có hình dạng khác: $2 : 5$ không bằng $5 : 8$. Một phép phóng to nhân mọi độ dài với cùng một số. Với hệ số phóng 2.5, bản sao có kích thước 5 cm và 12.5 cm.
:::

::: check chk:scl-draw
1. Một cánh đồng có kích thước 80 m và 50 m. Hãy tìm kích thước của nó trên một sơ đồ tỉ lệ $1 : 1000$.
2. Một hình chữ nhật 4 cm và 6 cm được phóng to với hệ số phóng 1.5. Hãy tìm các độ dài mới. Hệ số phóng nào đưa bản sao trở về hình chữ nhật ban đầu?
3. Một cây cầu dài 240 m phải vừa trong 15 cm trên một hình vẽ. Những tỉ lệ nào trong các tỉ lệ $1 : 1000$, $1 : 2000$ và $1 : 5000$ vừa? Tỉ lệ nào tốt nhất?
:::
