---
title: "Dao động nhỏ"
source: content/C8-classical-mechanics/04-small-oscillations/index.md
source_hash: "a91b0dfc"
translator: agent
reviewed_by: ""
---

Kéo hai quả nặng của một con lắc kép lệch một chút sang một bên rồi thả ra. Chuyển động thường trông không đều đặn, nhưng có hai cách xuất phát đặc biệt. Nếu thanh dưới nghiêng gấp $\sqrt2$ lần thanh trên, về cùng một phía, thì cả hai thanh đu cùng nhau theo một nhịp chậm. Nếu nó nghiêng gấp $\sqrt2$ lần về phía kia, thì chúng đu ngược nhau theo một nhịp nhanh hơn. @fig:sosc-opening cho thấy cả hai kiểu. Mọi chuyển động nhỏ đều gần với một tổng của hai kiểu này.

::: figure fig:sosc-opening {fig=c8-sosc-opening width=0.95}
Hai kiểu chuyển động của một con lắc kép với các khối lượng bằng nhau và các thanh bằng nhau gần trạng thái nghỉ, theo đơn vị thời gian với $g/\ell = 1$. Mỗi hình cho thấy bảy vị trí của các thanh, cách đều nhau về thời gian trong nửa chu kỳ, với các góc được phóng to. (a) Trong kiểu chậm cả hai thanh nghiêng về cùng một phía. (b) Trong kiểu nhanh chúng nghiêng về hai phía ngược nhau.
:::

Chương này giải thích những kiểu như vậy cho mọi hệ gần một vị trí cân bằng. Trước hết ta tìm hiểu khi nào một hệ ở lại gần vị trí cân bằng của nó. Rồi ta thay năng lượng bằng phần bậc hai của nó, và đại số tuyến tính tách phần này thành các dao động tử độc lập, mỗi bậc tự do một dao động tử. Ta tính chúng cho các con lắc, một chuỗi khối lượng và một phân tử, và hỏi một lò xo cứng hơn hay một ràng buộc thay đổi chúng thế nào. Trong hai mục cuối, một lực, hay một sự thay đổi của chính hệ, tác dụng theo một nhịp cố định. Loại thứ hai có thể làm một cái đu lên cao, hoặc giữ một con lắc đứng ngược.

## Mục tiêu

Sau chương này, bạn có thể:

- tìm các vị trí cân bằng của một hệ tự nhiên, và chứng minh tính ổn định tại một cực tiểu ngặt;
- viết các phương trình tuyến tính gần một vị trí cân bằng từ hai ma trận đối xứng;
- tính các dao động chuẩn và các tần số chuẩn, và nhận ra một dao động không;
- giải thích hiện tượng phách, và tìm chu kỳ của nó;
- chặn tần số thấp nhất, và nói một lò xo cứng hơn hay một ràng buộc dịch các tần số thế nào;
- tìm đáp ứng với một lực tuần hoàn, tại cộng hưởng và xa cộng hưởng;
- quyết định tính ổn định của một phương trình $q'' = -c(t)q$ có hệ số tuần hoàn từ một vết.

## Kiến thức cần có

Từ Chương 2 bạn cần các [[natural-mechanical-system|hệ cơ học tự nhiên]] (@def:lagm-natural-system), các phương trình chuyển động của chúng (@eq:lagm-natural-equations) và năng lượng của chúng (@thm:lagm-energy). Từ A1 bạn cần [[quadratic-form|dạng toàn phương]] của một ma trận đối xứng, các ma trận [[positive-definite|xác định dương]], [[cholesky-factorization|phân tích Cholesky]], định lý phổ (@thm:spectral-real) và [[rayleigh-quotient|thương Rayleigh]] (@def:rayleigh-quotient). Từ N4 bạn cần [[resonance|cộng hưởng]] (@prop:lsys-resonance), phép [[linearization|tuyến tính hóa]] tại một điểm cân bằng (@def:lzn-linearization), các định lý của Lyapunov và Chetaev (@thm:lyap-stability, @thm:lyap-chetaev), và [[monodromy-matrix|ma trận đơn đạo]] (@def:lvar-monodromy) cùng với [[hill-equation|phương trình Hill]] (@thm:lvar-hill).
