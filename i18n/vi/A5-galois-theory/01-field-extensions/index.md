---
title: Mở rộng trường và bậc
source: content/A5-galois-theory/01-field-extensions/index.md
source_hash: "dd1d15a7"
translator: agent
reviewed_by: ""
---

Hãy đánh dấu các cặp số nguyên $(a, b)$ với $\lvert a \rvert, \lvert b \rvert \le 3$, và gửi mỗi cặp tới số thực $a + b\sqrt 2$ (@fig:fext-opening). Lưới các cặp có hai chiều, nhưng các số nằm trên một đường thẳng, và không có hai cặp nào rơi vào cùng một số. Các số $a + b\sqrt 2$ với $a$ và $b$ hữu tỉ tạo thành một trường. Trường này nằm trong $\mathbb{R}$, nhưng nó là một mặt phẳng trên $\mathbb{Q}$, với cơ sở $1$ và $\sqrt 2$. Số chiều của nó, 2, là thước đo đầu tiên cho biết $\sqrt 2$ cách các số hữu tỉ bao xa.

::: figure fig:fext-opening {fig=a5-fext-opening width=0.95}
Bên trái: các cặp $(a, b)$ với $\lvert a \rvert, \lvert b \rvert \le 3$ như các điểm của một lưới. Bên phải: cùng các cặp đó được gửi tới $a + b\sqrt 2$ trên đường thẳng thực, với ba cặp được đánh dấu trong cả hai khung. Không có hai cặp nào cho cùng một số, vì $\sqrt 2$ vô tỉ. Vậy trường $\mathbb{Q}(\sqrt 2)$ là một đường thẳng các số thực và cũng là một mặt phẳng trên $\mathbb{Q}$.
:::

Lý thuyết Galois nghiên cứu các trường nằm giữa hai trường, và các phép đối xứng giữ cố định trường nhỏ hơn. Trước các phép đối xứng, ta cần chính các trường và một cách để đo chúng. Chương này bắt đầu với bốn trường mà bạn có thể tính toán bằng tay: $\mathbb{Q}(\sqrt 2, \sqrt 3)$, $\mathbb{Q}(\sqrt[3]{2})$, các trường $\mathbb{Q}(i)$ và $\mathbb{Q}(\omega)$ của các căn của đơn vị, và trường $\mathbb{F}_4$ có bốn phần tử. Sau đó chương làm chính xác hình dạng chung của chúng. Một mở rộng trường $L/K$ là một trường $L$ chứa $K$, và bậc $[L : K]$ của nó là số chiều của $L$ như một không gian vectơ trên $K$. Một phần tử của $L$ là đại số khi nó là một nghiệm của một đa thức trên $K$, và khi đó trường $K(\alpha)$ mà nó sinh ra là $K[x]/(m)$ với $m$ là đa thức tối tiểu của nó. Công thức tháp nhân các bậc, và nhờ nó ta có thể chỉ ra rằng $\sqrt 2 + \sqrt[3]{3}$ có bậc 6 mà không cần tính đa thức tối tiểu của nó. Một gói Go ngắn tính toán trong các trường này với các số hữu tỉ chính xác: tích, nghịch đảo, chuẩn, vết và đa thức tối tiểu. Mọi chương sau đều dùng nó.

## Mục tiêu

Học xong chương này, bạn có thể:

- tính tổng, tích và nghịch đảo trong các trường như $\mathbb{Q}(\sqrt 2, \sqrt 3)$ và $\mathbb{Q}(\sqrt[3]{2})$, bằng tay và bằng thuật toán Euclid mở rộng;
- tìm đa thức tối tiểu và bậc của một phần tử đại số, và chứng minh rằng một đa thức là đa thức tối tiểu;
- tính bậc bằng công thức tháp, và vẽ dàn các trường trung gian của một mở rộng nhỏ;
- tính chuẩn và vết của một phần tử như định thức và vết của một ma trận;
- chứng minh rằng tổng, tích và nghịch đảo của các phần tử đại số là đại số.

## Kiến thức cần có

Từ A2 bạn cần [[field|trường]] và [[characteristic|đặc số]] của chúng (Chương 1), [[extension-degree|bậc của một mở rộng trường]] và công thức tháp (Mục 1.7), [[minimal-polynomial|đa thức tối tiểu]] của một toán tử và [[irreducible-polynomial|đa thức bất khả quy]] (Chương 5), và [[companion-matrix|ma trận đồng hành]] (Chương 7). Từ A1 bạn cần [[determinant|định thức]] và [[trace|vết]] của một ma trận. Từ A4 bạn cần [[polynomial-ring|vành đa thức]] $K[x]$, trường $K[x]/(f)$ của một [[adjoined-root|nghiệm ghép thêm]] (Chương 2), [[ring-norm|chuẩn]] trên $\mathbb{Z}[\sqrt d]$ (Chương 3) và [[eisenstein-criterion|tiêu chuẩn Eisenstein]] (Chương 6). Từ F1 bạn cần [[extended-euclidean-algorithm|thuật toán Euclid mở rộng]]. Từ các tập sách phổ thông bạn cần [[algebraic-number|số đại số]].
