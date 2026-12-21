# Flutter kit (ready code)
Flutter code only. It does not replace SKILL.md: ignore mentions of "Part D/G" here.
Not compiled by the author: run `flutter analyze` after pasting. SKILL.md rules override anything here.

## PART B. pubspec (add; use latest stable versions via `flutter pub add`)

```yaml
dependencies:
  flutter: { sdk: flutter }
  flutter_localizations: { sdk: flutter }
  google_fonts:
  lottie:
  shared_preferences:
  intl:
  # optional, use if needed:
  flutter_animate:      # chained entrance animations
  go_router:            # navigation for >4 screens
  flutter_riverpod:     # state (or Bloc), keep logic out of widgets
  drift:                # or isar/hive for local DB
  dynamic_color:        # Android 12+ system colors toggle
flutter:
  uses-material-design: true
  assets: [assets/lottie/]
```
Run `flutter pub get`, `dart format .`, `flutter analyze` and fix every warning before finishing.

---

## PART C. Code to paste (compiles on current stable Flutter 3.27+; if `withValues` is unavailable use `withOpacity`)

### C1. `lib/core/tokens.dart`
```dart
import 'package:flutter/material.dart';

class R {
  static const xs = 8.0, sm = 12.0, md = 16.0, lg = 24.0, xl = 28.0, xxl = 32.0, pill = 999.0;
}
class S {
  static const x1 = 4.0, x2 = 8.0, x3 = 12.0, x4 = 16.0, x5 = 20.0, x6 = 24.0, x7 = 32.0, x8 = 48.0;
}
class Dur {
  static const fast = Duration(milliseconds: 140), med = Duration(milliseconds: 260), slow = Duration(milliseconds: 520);
}

@immutable
class AppColors extends ThemeExtension<AppColors> {
  const AppColors({
    required this.bg, required this.surface1, required this.surface2, required this.surface3,
    required this.border, required this.text, required this.textDim, required this.textFaint,
    required this.accent, required this.onAccent, required this.accentSoft,
    required this.success, required this.danger, required this.warn, required this.warnBg,
    required this.bubbleA, required this.bubbleB, required this.dark,
  });
  final Color bg, surface1, surface2, surface3, border, text, textDim, textFaint;
  final Color accent, onAccent, accentSoft, success, danger, warn, warnBg, bubbleA, bubbleB;
  final bool dark;

  static AppColors of(BuildContext context) => Theme.of(context).extension<AppColors>()!;

  /// warm=true -> paper/charcoal, warm=false -> mist/midnight
  static AppColors make({required Brightness brightness, required Color accent, bool warm = true}) {
    final dark = brightness == Brightness.dark;
    final p = dark
        ? (warm
            ? const [0xFF1F1F1E, 0xFF262624, 0xFF2F2E2B, 0xFF3A3935, 0xFFECE9E1, 0xFFA9A59C, 0xFF77736B]
            : const [0xFF0A0C10, 0xFF12151B, 0xFF181C24, 0xFF212631, 0xFFE8EAF0, 0xFF9AA1B0, 0xFF646B7A])
        : (warm
            ? const [0xFFF4F3EE, 0xFFFFFFFF, 0xFFECEAE3, 0xFFE3E0D7, 0xFF1A1915, 0xFF6B675E, 0xFF9A968C]
            : const [0xFFF1F3F8, 0xFFFFFFFF, 0xFFEAEDF3, 0xFFDFE3EC, 0xFF0F172A, 0xFF4B5468, 0xFF8089A0]);
    final text = Color(p[4]);
    final lum = accent.computeLuminance();
    return AppColors(
      bg: Color(p[0]), surface1: Color(p[1]), surface2: Color(p[2]), surface3: Color(p[3]),
      text: text, textDim: Color(p[5]), textFaint: Color(p[6]),
      border: text.withValues(alpha: .08),
      accent: accent, onAccent: lum > .6 ? const Color(0xFF111111) : Colors.white,
      accentSoft: accent.withValues(alpha: dark ? .18 : .12),
      success: dark ? const Color(0xFF34C38F) : const Color(0xFF22A06B),
      danger: dark ? const Color(0xFFF0625A) : const Color(0xFFD6453D),
      warn: dark ? const Color(0xFFF5A524) : const Color(0xFFB7791F),
      warnBg: dark ? const Color(0xFF3A2A10) : const Color(0xFFFFF4E0),
      bubbleA: dark ? const Color(0xFF1B2A8C) : const Color(0xFF2B3FD0),
      bubbleB: dark ? const Color(0xFF0C1260) : const Color(0xFF1A2A9E),
      dark: dark,
    );
  }

  @override
  AppColors copyWith() => this;
  @override
  AppColors lerp(ThemeExtension<AppColors>? other, double t) {
    if (other is! AppColors) return this;
    Color l(Color a, Color b) => Color.lerp(a, b, t)!;
    return AppColors(
      bg: l(bg, other.bg), surface1: l(surface1, other.surface1), surface2: l(surface2, other.surface2),
      surface3: l(surface3, other.surface3), border: l(border, other.border), text: l(text, other.text),
      textDim: l(textDim, other.textDim), textFaint: l(textFaint, other.textFaint),
      accent: l(accent, other.accent), onAccent: l(onAccent, other.onAccent),
      accentSoft: l(accentSoft, other.accentSoft), success: l(success, other.success),
      danger: l(danger, other.danger), warn: l(warn, other.warn), warnBg: l(warnBg, other.warnBg),
      bubbleA: l(bubbleA, other.bubbleA), bubbleB: l(bubbleB, other.bubbleB), dark: t < .5 ? dark : other.dark,
    );
  }
}

extension Ctx on BuildContext {
  AppColors get c => AppColors.of(this);
  TextTheme get t => Theme.of(this).textTheme;
}
```

### C2. `lib/core/theme.dart`
```dart
import 'package:flutter/material.dart';
import 'package:google_fonts/google_fonts.dart';
import 'tokens.dart';

ThemeData buildTheme({required Brightness brightness, required Color accent, bool warm = true}) {
  final c = AppColors.make(brightness: brightness, accent: accent, warm: warm);
  final scheme = ColorScheme.fromSeed(seedColor: accent, brightness: brightness).copyWith(
    primary: c.accent, onPrimary: c.onAccent, surface: c.surface1, onSurface: c.text,
    error: c.danger, outline: c.border,
  );
  final base = ThemeData(useMaterial3: true, brightness: brightness, colorScheme: scheme);
  var tt = GoogleFonts.ibmPlexSansArabicTextTheme(base.textTheme).apply(bodyColor: c.text, displayColor: c.text);
  final serif = GoogleFonts.newsreader(); // Latin display; Arabic falls back to the body font
  tt = tt.copyWith(
    displayLarge: serif.copyWith(fontSize: 40, height: 1.15, color: c.text, fontWeight: FontWeight.w500),
    displayMedium: serif.copyWith(fontSize: 32, height: 1.2, color: c.text, fontWeight: FontWeight.w500),
    headlineSmall: tt.headlineSmall?.copyWith(fontSize: 24, fontWeight: FontWeight.w700, letterSpacing: -.2),
    titleLarge: tt.titleLarge?.copyWith(fontSize: 20, fontWeight: FontWeight.w700),
    titleMedium: tt.titleMedium?.copyWith(fontSize: 17, fontWeight: FontWeight.w600),
    bodyLarge: tt.bodyLarge?.copyWith(fontSize: 17, height: 1.6),
    bodyMedium: tt.bodyMedium?.copyWith(fontSize: 15, height: 1.55, color: c.textDim),
    bodySmall: tt.bodySmall?.copyWith(fontSize: 13, color: c.textFaint),
    labelLarge: tt.labelLarge?.copyWith(fontSize: 16, fontWeight: FontWeight.w600),
  );
  return base.copyWith(
    scaffoldBackgroundColor: c.bg,
    textTheme: tt,
    extensions: [c],
    splashFactory: InkSparkle.splashFactory,
    dividerTheme: DividerThemeData(color: c.border, thickness: 1, space: 1),
    iconTheme: IconThemeData(color: c.textDim, size: 24),
    appBarTheme: AppBarTheme(
      backgroundColor: c.bg, surfaceTintColor: Colors.transparent, elevation: 0, scrolledUnderElevation: 0,
      centerTitle: false, titleTextStyle: tt.titleLarge, iconTheme: IconThemeData(color: c.text),
    ),
    switchTheme: SwitchThemeData(
      thumbColor: WidgetStateProperty.resolveWith((s) => s.contains(WidgetState.selected) ? c.onAccent : c.textDim),
      trackColor: WidgetStateProperty.resolveWith((s) => s.contains(WidgetState.selected) ? c.accent : c.surface3),
      trackOutlineColor: WidgetStateProperty.all(Colors.transparent),
    ),
    snackBarTheme: SnackBarThemeData(
      behavior: SnackBarBehavior.floating, backgroundColor: c.text,
      contentTextStyle: tt.bodyMedium?.copyWith(color: c.bg),
      shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(R.pill)),
    ),
    bottomSheetTheme: BottomSheetThemeData(
      backgroundColor: c.surface1, surfaceTintColor: Colors.transparent, showDragHandle: true,
      shape: const RoundedRectangleBorder(borderRadius: BorderRadius.vertical(top: Radius.circular(R.xl))),
    ),
    pageTransitionsTheme: const PageTransitionsTheme(builders: {
      TargetPlatform.android: FadeForwardsPageTransitionsBuilder(),
      TargetPlatform.iOS: CupertinoPageTransitionsBuilder(),
    }),
  );
}
```
(If `FadeForwardsPageTransitionsBuilder` does not exist in the Flutter version, use `ZoomPageTransitionsBuilder()`.)

### C3. `lib/core/theme_controller.dart` (persisted theme + accent + mood)
```dart
import 'package:flutter/material.dart';
import 'package:shared_preferences/shared_preferences.dart';

class ThemeController extends ChangeNotifier {
  ThemeMode mode = ThemeMode.system;
  Color accent = const Color(0xFF5B5BD6);
  bool warm = true;

  Future<void> load() async {
    final p = await SharedPreferences.getInstance();
    mode = ThemeMode.values[p.getInt('mode') ?? 0];
    accent = Color(p.getInt('accent') ?? accent.toARGB32());
    warm = p.getBool('warm') ?? true;
    notifyListeners();
  }
  Future<void> _save() async {
    final p = await SharedPreferences.getInstance();
    await p.setInt('mode', mode.index);
    await p.setInt('accent', accent.toARGB32());
    await p.setBool('warm', warm);
  }
  void setMode(ThemeMode m) { mode = m; notifyListeners(); _save(); }
  void setAccent(Color c) { accent = c; notifyListeners(); _save(); }
  void setWarm(bool v) { warm = v; notifyListeners(); _save(); }
}
final themeCtl = ThemeController();
```

### C4. `lib/main.dart`
```dart
import 'package:flutter/material.dart';
import 'package:flutter_localizations/flutter_localizations.dart';
import 'core/theme.dart';
import 'core/theme_controller.dart';
import 'features/home/home_shell.dart';

Future<void> main() async {
  WidgetsFlutterBinding.ensureInitialized();
  await themeCtl.load();
  runApp(const App());
}

class App extends StatelessWidget {
  const App({super.key});
  @override
  Widget build(BuildContext context) => ListenableBuilder(
        listenable: themeCtl,
        builder: (_, __) => MaterialApp(
          debugShowCheckedModeBanner: false,
          title: 'App',
          themeMode: themeCtl.mode,
          theme: buildTheme(brightness: Brightness.light, accent: themeCtl.accent, warm: themeCtl.warm),
          darkTheme: buildTheme(brightness: Brightness.dark, accent: themeCtl.accent, warm: themeCtl.warm),
          locale: const Locale('ar'), // remove for English-only apps
          supportedLocales: const [Locale('ar'), Locale('en')],
          localizationsDelegates: GlobalMaterialLocalizations.delegates,
          home: const HomeShell(),
        ),
      );
}
```
Always use `EdgeInsetsDirectional`, `AlignmentDirectional`, `TextAlign.start`, `PositionedDirectional`. Keep code/paths in `Directionality(textDirection: TextDirection.ltr, ...)`. `Icons.chevron_right` mirrors automatically in RTL.

### C5. `lib/core/widgets.dart` (the component kit)

```dart
import 'package:flutter/material.dart';
import 'package:lottie/lottie.dart';
import 'dart:ui' show ImageFilter;
import 'tokens.dart';

/// Cheap staggered entrance. Wrap each list item: Reveal(index: i, child: ...)
class Reveal extends StatelessWidget {
  const Reveal({super.key, required this.child, this.index = 0});
  final Widget child; final int index;
  @override
  Widget build(BuildContext context) => TweenAnimationBuilder<double>(
        tween: Tween(begin: 0, end: 1),
        duration: Duration(milliseconds: 320 + index * 70),
        curve: Curves.easeOutCubic,
        builder: (_, v, w) => Opacity(opacity: v, child: Transform.translate(offset: Offset(0, (1 - v) * 14), child: w)),
        child: child,
      );
}

/// Tap feedback: scale .97 + haptic
class Tap extends StatefulWidget {
  const Tap({super.key, required this.child, this.onTap, this.radius = R.pill});
  final Widget child; final VoidCallback? onTap; final double radius;
  @override State<Tap> createState() => _TapState();
}
class _TapState extends State<Tap> {
  bool _down = false;
  @override
  Widget build(BuildContext context) => GestureDetector(
        behavior: HitTestBehavior.opaque,
        onTapDown: (_) => setState(() => _down = true),
        onTapCancel: () => setState(() => _down = false),
        onTapUp: (_) => setState(() => _down = false),
        onTap: widget.onTap == null ? null : () { Feedback.forTap(context); widget.onTap!(); },
        child: AnimatedScale(scale: _down ? .97 : 1, duration: Dur.fast, curve: Curves.easeOut, child: widget.child),
      );
}

class AppCard extends StatelessWidget {
  const AppCard({super.key, required this.child, this.padding = const EdgeInsets.all(S.x5), this.radius = R.xl, this.color, this.borderColor});
  final Widget child; final EdgeInsetsGeometry padding; final double radius; final Color? color, borderColor;
  @override
  Widget build(BuildContext context) {
    final c = context.c;
    return Container(
      padding: padding,
      decoration: BoxDecoration(
        color: color ?? c.surface1,
        borderRadius: BorderRadius.circular(radius),
        border: Border.all(color: borderColor ?? c.border),
        boxShadow: c.dark ? null : const [BoxShadow(color: Color(0x0F141408), blurRadius: 24, offset: Offset(0, 8))],
      ),
      child: child,
    );
  }
}

enum PillKind { primary, dark, ghost }
class PillButton extends StatelessWidget {
  const PillButton({super.key, required this.label, this.icon, this.onPressed, this.kind = PillKind.primary, this.expanded = true, this.loading = false});
  final String label; final IconData? icon; final VoidCallback? onPressed; final PillKind kind; final bool expanded, loading;
  @override
  Widget build(BuildContext context) {
    final c = context.c;
    final (bg, fg, side) = switch (kind) {
      PillKind.primary => (c.accent, c.onAccent, Colors.transparent),
      PillKind.dark => (c.text, c.bg, Colors.transparent),
      PillKind.ghost => (Colors.transparent, c.text, c.border),
    };
    final child = Row(mainAxisSize: expanded ? MainAxisSize.max : MainAxisSize.min, mainAxisAlignment: MainAxisAlignment.center, children: [
      if (loading) SizedBox(width: 20, height: 20, child: CircularProgressIndicator(strokeWidth: 2, color: fg))
      else ...[
        if (icon != null) ...[Icon(icon, size: 20, color: fg), const SizedBox(width: S.x2)],
        Text(label, style: context.t.labelLarge?.copyWith(color: fg)),
      ],
    ]);
    return Opacity(
      opacity: onPressed == null ? .45 : 1,
      child: Tap(
        onTap: loading ? null : onPressed,
        child: Container(
          height: 54, padding: const EdgeInsets.symmetric(horizontal: S.x6),
          decoration: BoxDecoration(color: bg, borderRadius: BorderRadius.circular(R.pill), border: Border.all(color: side)),
          child: child,
        ),
      ),
    );
  }
}

class RoundIconButton extends StatelessWidget {
  const RoundIconButton({super.key, required this.icon, this.onTap, this.size = 48, this.filled = true, this.tooltip});
  final IconData icon; final VoidCallback? onTap; final double size; final bool filled; final String? tooltip;
  @override
  Widget build(BuildContext context) {
    final c = context.c;
    return Tooltip(
      message: tooltip ?? '',
      child: Tap(onTap: onTap, child: Container(
        width: size, height: size,
        decoration: BoxDecoration(shape: BoxShape.circle, color: filled ? c.surface3 : Colors.transparent),
        child: Icon(icon, size: 22, color: c.text),
      )),
    );
  }
}

class AppChip extends StatelessWidget {
  const AppChip({super.key, required this.label, this.icon, this.selected = false, this.onTap, this.onDelete, this.mono = false, this.dashed = false});
  final String label; final IconData? icon; final bool selected, mono, dashed; final VoidCallback? onTap, onDelete;
  @override
  Widget build(BuildContext context) {
    final c = context.c;
    final fg = selected ? c.accent : c.textDim;
    return Tap(
      onTap: onTap,
      child: Container(
        height: 40, padding: const EdgeInsetsDirectional.only(start: 14, end: 14),
        decoration: BoxDecoration(
          color: selected ? c.accentSoft : c.surface3,
          borderRadius: BorderRadius.circular(R.pill),
          border: Border.all(color: selected ? Colors.transparent : c.border),
        ),
        child: Row(mainAxisSize: MainAxisSize.min, children: [
          if (icon != null) ...[Icon(icon, size: 18, color: fg), const SizedBox(width: 8)],
          Text(label, style: (mono ? const TextStyle(fontFamily: 'monospace') : context.t.bodyMedium)?.copyWith(color: fg, fontSize: 14)),
          if (onDelete != null) ...[const SizedBox(width: 8), GestureDetector(onTap: onDelete, child: Icon(Icons.close_rounded, size: 18, color: fg))],
        ]),
      ),
    );
  }
}

/// Settings: label above + rounded group with inset hairlines
class SettingsGroup extends StatelessWidget {
  const SettingsGroup({super.key, this.title, required this.children});
  final String? title; final List<Widget> children;
  @override
  Widget build(BuildContext context) {
    final c = context.c;
    final rows = <Widget>[];
    for (var i = 0; i < children.length; i++) {
      rows.add(children[i]);
      if (i != children.length - 1) rows.add(Divider(height: 1, indent: 68, endIndent: 20, color: c.border));
    }
    return Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
      if (title != null) Padding(padding: const EdgeInsetsDirectional.only(start: 8, bottom: 10), child: Text(title!, style: context.t.bodyMedium)),
      Container(
        clipBehavior: Clip.antiAlias,
        decoration: BoxDecoration(
          color: c.surface1, borderRadius: BorderRadius.circular(R.xxl), border: Border.all(color: c.border),
          boxShadow: c.dark ? null : const [BoxShadow(color: Color(0x0F141408), blurRadius: 24, offset: Offset(0, 8))],
        ),
        child: Column(children: rows),
      ),
    ]);
  }
}

class SettingsTile extends StatelessWidget {
  const SettingsTile({super.key, required this.icon, required this.title, this.subtitle, this.value, this.trailing, this.onTap, this.showChevron = true});
  final IconData icon; final String title; final String? subtitle, value; final Widget? trailing; final VoidCallback? onTap; final bool showChevron;
  @override
  Widget build(BuildContext context) {
    final c = context.c;
    return InkWell(
      onTap: onTap,
      child: Padding(
        padding: const EdgeInsets.symmetric(horizontal: S.x5, vertical: 18),
        child: Row(children: [
          Icon(icon, size: 26, color: c.text),
          const SizedBox(width: S.x5),
          Expanded(child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
            Text(title, style: context.t.bodyLarge),
            if (subtitle != null) Text(subtitle!, style: context.t.bodyMedium),
          ])),
          if (value != null) Padding(padding: const EdgeInsetsDirectional.only(end: 8), child: Text(value!, style: context.t.bodyMedium)),
          if (trailing != null) trailing!
          else if (showChevron && onTap != null) Icon(Icons.chevron_right, color: c.textDim),
        ]),
      ),
    );
  }
}

/// Toggle card like "System Dynamic Colors": title + description + switch
class ToggleCard extends StatelessWidget {
  const ToggleCard({super.key, required this.title, required this.description, required this.value, required this.onChanged});
  final String title, description; final bool value; final ValueChanged<bool> onChanged;
  @override
  Widget build(BuildContext context) => AppCard(
        radius: R.xxl,
        child: Row(children: [
          Expanded(child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
            Text(title, style: context.t.titleMedium), const SizedBox(height: 4), Text(description, style: context.t.bodyMedium),
          ])),
          Switch(value: value, onChanged: onChanged),
        ]),
      );
}

/// Named color theme row (swatch + name + check)
class SwatchTile extends StatelessWidget {
  const SwatchTile({super.key, required this.name, required this.color, required this.selected, required this.onTap});
  final String name; final Color color; final bool selected; final VoidCallback onTap;
  @override
  Widget build(BuildContext context) {
    final c = context.c;
    return InkWell(onTap: onTap, child: Padding(
      padding: const EdgeInsets.symmetric(horizontal: S.x5, vertical: 16),
      child: Row(children: [
        Container(width: 40, height: 40, decoration: BoxDecoration(color: color, shape: BoxShape.circle, boxShadow: [BoxShadow(color: color.withValues(alpha: .35), blurRadius: 12, offset: const Offset(0, 4))])),
        const SizedBox(width: S.x5),
        Expanded(child: Text(name, style: context.t.bodyLarge)),
        AnimatedOpacity(opacity: selected ? 1 : 0, duration: Dur.fast, child: Icon(Icons.check_rounded, color: c.accent)),
      ]),
    ));
  }
}

/// Floating bottom navigation pill (Artifacts / Code / Projects / Chat style)
class NavItem { const NavItem(this.icon, this.label); final IconData icon; final String label; }
class FloatingNavPill extends StatelessWidget {
  const FloatingNavPill({super.key, required this.items, required this.index, required this.onChanged});
  final List<NavItem> items; final int index; final ValueChanged<int> onChanged;
  @override
  Widget build(BuildContext context) {
    final c = context.c;
    return SafeArea(
      minimum: const EdgeInsets.fromLTRB(16, 0, 16, 12),
      child: ClipRRect(
        borderRadius: BorderRadius.circular(40),
        child: BackdropFilter(
          filter: ImageFilter.blur(sigmaX: 18, sigmaY: 18),
          child: Container(
            padding: const EdgeInsets.all(6),
            decoration: BoxDecoration(color: c.surface1.withValues(alpha: .9), borderRadius: BorderRadius.circular(40), border: Border.all(color: c.border)),
            child: Row(children: [
              for (var i = 0; i < items.length; i++)
                Expanded(child: Tap(
                  onTap: () => onChanged(i),
                  child: AnimatedContainer(
                    duration: Dur.med, curve: Curves.easeOutCubic,
                    padding: const EdgeInsets.symmetric(vertical: 10),
                    decoration: BoxDecoration(color: i == index ? c.surface3 : Colors.transparent, borderRadius: BorderRadius.circular(32)),
                    child: Column(mainAxisSize: MainAxisSize.min, children: [
                      Icon(items[i].icon, size: 26, color: i == index ? c.text : c.textDim),
                      const SizedBox(height: 4),
                      Text(items[i].label, style: context.t.bodySmall?.copyWith(color: i == index ? c.text : c.textDim, fontWeight: FontWeight.w600)),
                    ]),
                  ),
                )),
            ]),
          ),
        ),
      ),
    );
  }
}

/// Composer: banner strip, chips, input, plus / mode chip / model pill / send-stop
class Composer extends StatefulWidget {
  const Composer({super.key, required this.onSend, this.onStop, this.busy = false, this.hint = 'اسأل أي حاجة…', this.modelLabel, this.onModelTap, this.onAttach, this.chips = const [], this.banner, this.leading});
  final ValueChanged<String> onSend; final VoidCallback? onStop, onModelTap, onAttach;
  final bool busy; final String hint; final String? modelLabel;
  final List<Widget> chips; final Widget? banner; final List<Widget>? leading;
  @override State<Composer> createState() => _ComposerState();
}
class _ComposerState extends State<Composer> {
  final _ctrl = TextEditingController();
  final _focus = FocusNode();
  @override void initState() { super.initState(); _ctrl.addListener(() => setState(() {})); _focus.addListener(() => setState(() {})); }
  @override void dispose() { _ctrl.dispose(); _focus.dispose(); super.dispose(); }
  bool get _can => _ctrl.text.trim().isNotEmpty;
  void _send() { if (!_can) return; widget.onSend(_ctrl.text.trim()); _ctrl.clear(); }
  @override
  Widget build(BuildContext context) {
    final c = context.c;
    final sendBg = widget.busy ? c.text : (_can ? c.accent : c.surface3);
    final sendFg = widget.busy ? c.bg : (_can ? c.onAccent : c.textFaint);
    return AnimatedContainer(
      duration: Dur.med, curve: Curves.easeOut,
      margin: const EdgeInsets.fromLTRB(12, 0, 12, 12), padding: const EdgeInsets.all(S.x4),
      decoration: BoxDecoration(
        color: c.surface1, borderRadius: BorderRadius.circular(R.xxl),
        border: Border.all(color: _focus.hasFocus ? c.accent.withValues(alpha: .5) : c.border, width: _focus.hasFocus ? 1.5 : 1),
        boxShadow: c.dark ? null : const [BoxShadow(color: Color(0x14141408), blurRadius: 28, offset: Offset(0, 10))],
      ),
      child: Column(mainAxisSize: MainAxisSize.min, crossAxisAlignment: CrossAxisAlignment.start, children: [
        if (widget.banner != null) Padding(padding: const EdgeInsets.only(bottom: S.x3), child: widget.banner),
        if (widget.chips.isNotEmpty) Padding(padding: const EdgeInsets.only(bottom: S.x3), child: Wrap(spacing: 8, runSpacing: 8, children: widget.chips)),
        TextField(
          controller: _ctrl, focusNode: _focus, minLines: 1, maxLines: 6, textInputAction: TextInputAction.newline,
          style: context.t.bodyLarge,
          decoration: InputDecoration.collapsed(hintText: widget.hint, hintStyle: context.t.bodyLarge?.copyWith(color: c.textFaint)),
        ),
        const SizedBox(height: S.x4),
        Row(children: [
          RoundIconButton(icon: Icons.add_rounded, onTap: widget.onAttach, size: 46, tooltip: 'إضافة'),
          ...?widget.leading?.map((w) => Padding(padding: const EdgeInsetsDirectional.only(start: 8), child: w)),
          const Spacer(),
          if (widget.modelLabel != null) Tap(
            onTap: widget.onModelTap,
            child: Container(
              height: 46, padding: const EdgeInsets.symmetric(horizontal: 16),
              decoration: BoxDecoration(color: c.surface3, borderRadius: BorderRadius.circular(R.pill)),
              child: Row(children: [Text(widget.modelLabel!, style: context.t.bodyMedium?.copyWith(color: c.text)), const SizedBox(width: 4), Icon(Icons.expand_more_rounded, size: 18, color: c.textDim)]),
            ),
          ),
          const SizedBox(width: 8),
          Tap(
            onTap: widget.busy ? widget.onStop : (_can ? _send : null),
            child: AnimatedContainer(
              duration: Dur.med, width: 50, height: 50,
              decoration: BoxDecoration(color: sendBg, shape: BoxShape.circle),
              child: AnimatedSwitcher(duration: Dur.fast,
                child: Icon(widget.busy ? Icons.stop_rounded : Icons.arrow_upward_rounded, key: ValueKey(widget.busy), color: sendFg)),
            ),
          ),
        ]),
      ]),
    );
  }
}

/// Collapsible tool/steps trace ("Researching the topic")
enum StepStatus { running, done, failed }
class TraceStep {
  const TraceStep({required this.icon, required this.label, this.duration, this.status = StepStatus.done, this.onTap});
  final IconData icon; final String label; final String? duration; final StepStatus status; final VoidCallback? onTap;
}
class StepTrace extends StatefulWidget {
  const StepTrace({super.key, required this.title, required this.steps, this.initiallyOpen = true});
  final String title; final List<TraceStep> steps; final bool initiallyOpen;
  @override State<StepTrace> createState() => _StepTraceState();
}
class _StepTraceState extends State<StepTrace> {
  late bool _open = widget.initiallyOpen;
  @override
  Widget build(BuildContext context) {
    final c = context.c;
    return Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
      Tap(onTap: () => setState(() => _open = !_open), child: Row(mainAxisSize: MainAxisSize.min, children: [
        Text(widget.title, style: context.t.bodyLarge?.copyWith(color: c.text)),
        const SizedBox(width: 6),
        AnimatedRotation(turns: _open ? .5 : 0, duration: Dur.med, child: Icon(Icons.expand_more_rounded, size: 20, color: c.textDim)),
      ])),
      AnimatedSize(
        duration: Dur.med, curve: Curves.easeOutCubic, alignment: Alignment.topCenter,
        child: _open ? Padding(padding: const EdgeInsets.only(top: S.x3), child: Column(children: [
          for (final s in widget.steps) InkWell(
            onTap: s.onTap, borderRadius: BorderRadius.circular(R.sm),
            child: Padding(padding: const EdgeInsets.symmetric(vertical: 9), child: Row(children: [
              s.status == StepStatus.running
                  ? SizedBox(width: 18, height: 18, child: CircularProgressIndicator(strokeWidth: 2, color: c.accent))
                  : Icon(s.icon, size: 20, color: s.status == StepStatus.failed ? c.danger : c.textDim),
              const SizedBox(width: 12),
              Expanded(child: Text(s.label, style: context.t.bodyMedium?.copyWith(color: s.status == StepStatus.failed ? c.danger : c.textDim))),
              if (s.status == StepStatus.failed) Padding(padding: const EdgeInsetsDirectional.only(end: 8), child: Icon(Icons.cancel_outlined, size: 16, color: c.danger)),
              if (s.duration != null) Text(s.duration!, style: context.t.bodySmall),
              if (s.onTap != null) Icon(Icons.chevron_right, size: 18, color: c.textFaint),
            ])),
          ),
        ])) : const SizedBox(width: double.infinity),
      ),
    ]);
  }
}

/// Code / result box (always LTR, mono)
class CodeBox extends StatelessWidget {
  const CodeBox(this.text, {super.key, this.onCopy});
  final String text; final VoidCallback? onCopy;
  @override
  Widget build(BuildContext context) {
    final c = context.c;
    return Directionality(textDirection: TextDirection.ltr, child: Container(
      width: double.infinity, padding: const EdgeInsets.all(S.x4),
      decoration: BoxDecoration(color: c.surface2, borderRadius: BorderRadius.circular(R.md), border: Border.all(color: c.border)),
      child: SelectableText(text, style: TextStyle(fontFamily: 'monospace', fontSize: 13.5, height: 1.5, color: c.text)),
    ));
  }
}

/// Bottom sheet for step details: label + code box sections, title row with duration
Future<void> showDetailSheet(BuildContext context, {required IconData icon, required String title, String? duration, required List<(String label, String code)> sections}) {
  return showModalBottomSheet(
    context: context, isScrollControlled: true,
    builder: (ctx) => SafeArea(child: Padding(
      padding: const EdgeInsets.fromLTRB(S.x5, 0, S.x5, S.x5),
      child: Column(mainAxisSize: MainAxisSize.min, crossAxisAlignment: CrossAxisAlignment.start, children: [
        Row(children: [
          Icon(icon, size: 20), const SizedBox(width: 10),
          Text(title, style: ctx.t.titleMedium), const SizedBox(width: 8),
          if (duration != null) Text(duration, style: ctx.t.bodySmall),
          const Spacer(),
          IconButton(onPressed: () => Navigator.pop(ctx), icon: const Icon(Icons.close_rounded)),
        ]),
        for (final s in sections) ...[
          const SizedBox(height: S.x4),
          Text(s.$1, style: ctx.t.bodySmall), const SizedBox(height: 8), CodeBox(s.$2),
        ],
      ]),
    )),
  );
}

/// Onboarding step dots: active dot is a longer pill
class StepDots extends StatelessWidget {
  const StepDots({super.key, required this.count, required this.index});
  final int count, index;
  @override
  Widget build(BuildContext context) {
    final c = context.c;
    return Row(mainAxisSize: MainAxisSize.min, children: [
      for (var i = 0; i < count; i++) AnimatedContainer(
        duration: Dur.med, curve: Curves.easeOutCubic, margin: const EdgeInsetsDirectional.only(end: 8),
        width: i == index ? 22 : 8, height: 8,
        decoration: BoxDecoration(color: i == index ? c.text : c.surface3, borderRadius: BorderRadius.circular(R.pill)),
      ),
    ]);
  }
}

/// Empty / loading / error / success states. Lottie with safe fallback.
class EmptyState extends StatelessWidget {
  const EmptyState({super.key, required this.title, required this.message, this.lottieAsset, this.icon = Icons.inbox_outlined, this.actionLabel, this.onAction});
  final String title, message; final String? lottieAsset; final IconData icon; final String? actionLabel; final VoidCallback? onAction;
  @override
  Widget build(BuildContext context) {
    final c = context.c;
    final fallback = Container(width: 96, height: 96, decoration: BoxDecoration(color: c.accentSoft, shape: BoxShape.circle), child: Icon(icon, size: 40, color: c.accent));
    return Center(child: Padding(padding: const EdgeInsets.all(S.x7), child: Column(mainAxisSize: MainAxisSize.min, children: [
      SizedBox(width: 180, height: 180, child: lottieAsset == null ? Center(child: fallback)
          : Lottie.asset(lottieAsset!, repeat: true, errorBuilder: (_, __, ___) => Center(child: fallback))),
      const SizedBox(height: S.x4),
      Text(title, style: context.t.titleLarge, textAlign: TextAlign.center),
      const SizedBox(height: 8),
      Text(message, style: context.t.bodyMedium, textAlign: TextAlign.center),
      if (actionLabel != null) ...[const SizedBox(height: S.x6), PillButton(label: actionLabel!, onPressed: onAction, expanded: false)],
    ])));
  }
}

/// Skeleton shimmer block (loading)
class Skeleton extends StatefulWidget {
  const Skeleton({super.key, this.height = 16, this.width, this.radius = R.sm});
  final double height, radius; final double? width;
  @override State<Skeleton> createState() => _SkeletonState();
}
class _SkeletonState extends State<Skeleton> with SingleTickerProviderStateMixin {
  late final _a = AnimationController(vsync: this, duration: const Duration(milliseconds: 1300))..repeat(reverse: true);
  @override void dispose() { _a.dispose(); super.dispose(); }
  @override
  Widget build(BuildContext context) {
    final c = context.c;
    return AnimatedBuilder(animation: _a, builder: (_, __) => Container(
      width: widget.width, height: widget.height,
      decoration: BoxDecoration(color: Color.lerp(c.surface2, c.surface3, _a.value), borderRadius: BorderRadius.circular(widget.radius)),
    ));
  }
}
```

### C6. Header / greeting pieces (use on home screens)
```dart
class Greeting extends StatelessWidget {
  const Greeting({super.key, required this.title, this.subtitle, this.mark});
  final String title; final String? subtitle; final Widget? mark;
  @override
  Widget build(BuildContext context) => Column(mainAxisSize: MainAxisSize.min, children: [
        if (mark != null) ...[mark!, const SizedBox(height: S.x5)],
        Text(title, textAlign: TextAlign.center, style: context.t.displayMedium),
        if (subtitle != null) ...[const SizedBox(height: 10), Text(subtitle!, textAlign: TextAlign.center, style: context.t.bodyMedium)],
      ]);
}
```
Brand mark: a small 56px accent-colored simple shape (starburst/sparkle drawn with `CustomPainter` or an SVG), never a stock icon in a gradient square.

### C7. Theme settings screen (pattern, reuse for any app)
```dart
const accents = <(String, Color)>[
  ('Default', Color(0xFF5B5BD6)), ('Aether Blue', Color(0xFF3D5E96)), ('Bamboo Green', Color(0xFF1B6B4A)),
  ('Twilight Purple', Color(0xFF5D5599)), ('Amber Gold', Color(0xFF8A5A00)), ('Smoky Rose', Color(0xFF86506E)),
  ('Terracotta Clay', Color(0xFF8C4B3B)), ('Frost Gray', Color(0xFF2B2F36)), ('Verdant Mint', Color(0xFF12B76A)),
];
// Screen = Scaffold(appBar: back + "الثيم") > ListView(padding 20) [
//   ToggleCard('ألوان النظام الديناميكية', 'مطابقة ألوان النظام (Android 12+)', ...),
//   SizedBox(16), ToggleCard('خلفية دافئة', 'بدّل بين الأدفأ (ورقي) والأبرد (أزرق)', value: themeCtl.warm, onChanged: themeCtl.setWarm),
//   SizedBox(16), SettingsGroup(children: [for (final a in accents) SwatchTile(name: a.$1, color: a.$2, selected: themeCtl.accent.toARGB32()==a.$2.toARGB32(), onTap: () => themeCtl.setAccent(a.$2))]),
//   SizedBox(24), SettingsGroup(title: 'الوضع', children: [SettingsTile(... 'فاتح/داكن/النظام' -> themeCtl.setMode)])
// ]
```

---

