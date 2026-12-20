---
title: Tính ngoại diên của hàm
source: content/F7-type-theory/11-identity-types/05-idty-funext.md
source_hash: "38568754"
translator: agent
reviewed_by: ""
---

Tính ngoại diên của hàm cho kiểu đồng nhất là phát biểu
$$ \Pi f\,g{:}(\Pi x{:}A.\,B\,x).\,(\Pi x{:}A.\,\mathrm{Id}(f\,x, g\,x)) \to \mathrm{Id}(f, g). $$
Chiều ngược lại là một định lý: từ $p : \mathrm{Id}(f, g)$, hạng thức $\mathrm{ap}_{\lambda h.\,h\,x}(p)$ của @prop:idty-ap là một đường từ $f\,x$ tới $g\,x$ với mỗi $x$.

Bản thân phát biểu này không có chứng minh nào bằng các quy tắc của Mục 11.2. Hofmann đã nghiên cứu khoảng trống này, cùng các cách thêm những nguyên lý ngoại diên vào lý thuyết kiểu nội hàm, trong luận án của ông [@hofmann1997]. Một lập luận dùng tính chính tắc: trong lý thuyết không có tiên đề, mỗi hạng thức đóng của một kiểu đồng nhất rút gọn về một $\mathrm{refl}$. Lấy $f = \lambda n.\,n + 0$ và $g = \lambda n.\,0 + n$ trên $\mathbb{N}$, với phép cộng đệ quy theo đối số thứ hai. Quy nạp theo $n$ cho một chứng minh đóng của $\Pi n.\,\mathrm{Id}(f\,n, g\,n)$. Nếu tính ngoại diên của hàm là một hạng thức đóng, nó sẽ cho một hạng thức đóng của $\mathrm{Id}(f, g)$, do đó $\mathrm{refl}_f : \mathrm{Id}(f, g)$ và $f \equiv g$. Nhưng $f$ rút gọn về $\lambda n.\,n$, còn $\lambda n.\,0 + n$ là một dạng chuẩn tắc khác.

Lean không lấy tính ngoại diên của hàm làm tiên đề. Nó chứng minh định lý `funext` từ các kiểu thương của F4, như @prop:sfq-funext-from-quot đã chỉ ra, và Lean 4.36.0 báo cáo điều này:

```text
#print axioms funext
'funext' depends on axioms: [Quot.sound]
```

Chứng minh này không đến từ các quy tắc của `Eq`: nó chuyển các hàm vào một thương, nơi `Quot.sound` làm cho các hàm bằng nhau theo từng điểm trở thành bằng nhau. Vậy tiên đề `Quot.sound` bổ sung cho Lean phần ngoại diên của đẳng thức mà các quy tắc bỏ sót.

Chương 8 đã cần nguyên lý này ở một chỗ. Các kiểu W của @def:indt-w-type có một hàm nhánh tại mỗi nút, và hai cây có các nhánh bằng nhau theo từng điểm chỉ bằng nhau nhờ tính ngoại diên của hàm. Vậy cách mã hóa ℕ như một kiểu W chỉ là một tương đương khi có nguyên lý này (@prop:indt-nat-w), và nửa về tính duy nhất của @thm:indt-w-initial cũng vậy. Mục 11.6 phát biểu rằng tiên đề đơn trị kéo theo tính ngoại diên của hàm (@thm:idty-ua-funext).
