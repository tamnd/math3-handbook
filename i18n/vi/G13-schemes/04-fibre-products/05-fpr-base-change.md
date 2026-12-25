---
title: "Đổi cơ sở"
source: content/G13-schemes/04-fibre-products/05-fpr-base-change.md
source_hash: "9678c616"
translator: agent
reviewed_by: ""
---

## Một cơ sở mới

Trong tích $X \times_S Y$ hai nhân tử có vai trò ngang nhau. Thường thì ta cho chúng các vai trò khác nhau. Ta xem $X$ là đối tượng cần quan tâm và dùng nhân tử kia để đổi cơ sở.

::: definition def:fpr-base-change (Phép đổi cơ sở)
Cho $X$ là một $S$-lược đồ và $S' \to S$ là một cấu xạ. **Phép đổi cơ sở của một lược đồ** $X$ sang $S'$ là $S'$-lược đồ $X_{S'} = X \times_S S'$, với phép chiếu thứ hai làm cấu xạ cấu trúc. Với $S' = \operatorname{Spec} A$ ta viết $X_A$. Một $S$-cấu xạ $u : X \to Y$ cho $S'$-cấu xạ $u_{S'} = u \times \mathrm{id}_{S'} : X_{S'} \to Y_{S'}$.
:::

::: lean def:fpr-base-change
:::

Cho $T$ là một $S'$-lược đồ. Một $S'$-cấu xạ $T \to X_{S'}$ là một cặp gồm một $S$-cấu xạ $T \to X$ và cấu xạ cấu trúc $T \to S'$. Vậy
$$ \operatorname{Hom}_{S'}(T, X_{S'}) = \operatorname{Hom}_S(T, X) . $$ {#eq:fpr-base-change}
Với giá trị trong các $S'$-lược đồ, phép đổi cơ sở có cùng các điểm như $X$. Với một $S$-lược đồ cho bởi các phương trình, $X_{S'}$ được cho bởi cùng các phương trình đó. Thật vậy, với $X = \operatorname{Spec} R[x_1, \dots, x_n]/(F_1, \dots, F_r)$ và $R \to R'$ ta có $X_{R'} = \operatorname{Spec} R'[x_1, \dots, x_n]/(F_1, \dots, F_r)$ theo @thm:tnsm-right-exact.

::: example ex:fpr-three-changes (Ba công dụng của phép đổi cơ sở)
1. *Phép rút gọn modulo $p$.* Với một lược đồ $X$ trên $\mathbb{Z}$, phép đổi cơ sở $X_{\mathbb{F}_p}$ là thớ trên $p$. Vành $\mathbb{Z}/m$ với một hợp số $m$ cũng cho một phép đổi cơ sở $X_{\mathbb{Z}/m}$, nhưng đây không phải là một thớ. Với đường tròn $C$, lược đồ $C_{\mathbb{Z}/6}$ là hợp rời của $C_{\mathbb{F}_2}$ và $C_{\mathbb{F}_3}$. Lược đồ $C_{\mathbb{Z}/4}$ có cùng các điểm như $C_{\mathbb{F}_2}$ và có nhiều hàm hơn.
2. *Mở rộng trường.* Với một lược đồ $X$ trên một trường $k$ và một trường $K$ trên $k$ ta được $X_K$. Với một mở rộng Galois hữu hạn $K$ của $k$, nhóm Galois tác động lên $X_K$ qua nhân tử thứ hai. Phép chiếu $X_K \to X$ không còn phân biệt một điểm với các liên hợp của nó. Với $k = \mathbb{R}$, một điểm của $\mathbb{A}^1_{\mathbb{R}}$ với trường thặng dư $\mathbb{C}$ có hai điểm nằm trên nó, đó là $z$ và $\bar z$.
3. *Hai thớ.* Cho $R$ là một vành định giá rời rạc với iđêan tối đại $(\pi)$, trường thặng dư $\kappa$ và trường các thương $K$. Lược đồ $\operatorname{Spec} R$ có hai điểm. Vậy một $R$-lược đồ $X$ có hai thớ: *thớ tổng quát* $X_K$ (một lược đồ con mở) và *thớ đặc biệt* $X_\kappa$.
:::

Thớ đặc biệt có thể phụ thuộc vào các phương trình chứ không chỉ vào thớ tổng quát.

::: example ex:fpr-two-models (Hai họ với cùng một thớ tổng quát)
Cho $R = \mathbb{Z}_{(5)}$, $X = \operatorname{Spec} R[x, y]/(xy - 1)$ và $X' = \operatorname{Spec} R[x, y]/(xy - 5)$. Trên $\mathbb{Q}$ phép thế $y \mapsto 5y$ cho một đẳng cấu giữa các thớ tổng quát. Thớ đặc biệt của $X$ là đường thẳng trên $\mathbb{F}_5$ bỏ đi một điểm. Thớ đặc biệt của $X'$ là đường cong $xy = 0$, hai đường thẳng. Vậy không thể nói về phép rút gọn modulo $5$ của một đường cong trên $\mathbb{Q}$ như thể chỉ có một. Trước hết bạn phải chọn các phương trình, tức là chọn một lược đồ trên $\mathbb{Z}_{(5)}$ với thớ tổng quát này.
:::

## Các tính chất được bảo toàn khi đổi cơ sở

Ta nói rằng một tính chất của các cấu xạ *được bảo toàn khi đổi cơ sở* nếu với mỗi $X \to S$ có tính chất đó, và mỗi $S' \to S$, cấu xạ $X_{S'} \to S'$ có tính chất đó. Một tính chất như vậy truyền từ $X \to S$ sang mọi thớ. Và nếu một đối tượng phổ dụng có nó thì mọi đối tượng sinh ra từ đối tượng ấy cũng có nó. Bảng sau gom các câu trả lời cho cuốn sách này.

| Tính chất của $X \to S$ | Được bảo toàn? | Ở đâu |
| --- | --- | --- |
| toàn ánh | có | @exr:fpr-surjective |
| đơn ánh | không | @exr:fpr-universally-injective |
| phép nhúng mở | có | @ex:fpr-open-intersection |
| phép nhúng đóng | có | @prop:fpr-immersions |
| tựa compact, afin, kiểu hữu hạn, hữu hạn | có | Chương 5 |
| tách, riêng | có | Chương 6 |
| trơn | có | Chương 10 |
| phẳng | có | Chương 11 |
| mọi thớ rút gọn | không | @ex:fpr-fields |
| mọi thớ bất khả quy hoặc liên thông | không | @sec:fpr-geometric |

Hai dòng cuối không phải là khiếm khuyết của khái niệm đổi cơ sở. Chúng cho thấy rằng “rút gọn” và “bất khả quy” là các điều kiện không đúng cho các họ. @sec:fpr-geometric cho các điều kiện đúng.

Một dãy $S'' \to S' \to S$ cho $(X_{S'})_{S''} = X_{S''}$, vì cả hai có các điểm của $X$ với giá trị trong các $S''$-lược đồ. Đây là việc ghép các hình vuông tích thớ (@prop:lim-pasting). Nói riêng, thớ của $X_{S'}$ trên $s' \in S'$ chỉ phụ thuộc vào thớ của $X$ trên ảnh $s$ của $s'$ và vào mở rộng $\kappa(s) \to \kappa(s')$ (@exr:fpr-pasting).

::: check chk:fpr-base-change
1. Cho $X = \operatorname{Spec}\mathbb{Z}[x]/(x^2 - 5)$. Tìm $X_{\mathbb{F}_5}$, $X_{\mathbb{Z}/25}$ và $X_{\mathbb{Q}}$. Những lược đồ nào trong số đó là rút gọn?
2. Cho $U \subseteq S$ là mở và $S' \to S$ là một cấu xạ có ảnh nằm trong $U$. So sánh $X_{S'}$ với $(X_U)_{S'}$.
3. Hãy đưa ra một lược đồ thứ ba trên $\mathbb{Z}_{(5)}$ có thớ tổng quát đẳng cấu với các thớ tổng quát trong @ex:fpr-two-models và có thớ đặc biệt không rút gọn.
:::
