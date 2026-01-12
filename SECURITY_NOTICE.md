# 🔐 SECURITY NOTICE - POST-UPLOAD ACTIONS REQUIRED

## ⚠️ CRITICAL: Read This Before Making Repository Public

This document outlines **MANDATORY security actions** that must be completed **AFTER** uploading this repository to GitHub but **BEFORE** deploying to production.

---

## 🚨 Why This Matters

Before uploading to GitHub, all sensitive credentials were removed from this repository for security. However, **the credentials that were removed must be rotated** (changed/regenerated) because:

1. They may have been committed in previous git history
2. They may exist in local copies or backups
3. Security best practice requires credential rotation after any exposure risk

---

## ✅ MANDATORY POST-UPLOAD ACTIONS

### **1. Rotate Google Earth Engine Credentials** 🛰️

**What to do:**
1. Go to [Google Cloud Console - Service Accounts](https://console.cloud.google.com/iam-admin/serviceaccounts)
2. Select your Earth Engine service account: `ra-agriprecise@agriprecsion-pakistan.iam.gserviceaccount.com`
3. **DELETE the old key** (`key ID: 80be9b93237ea1a631011fe70896ab0be7d10a22`)
4. **Create a new key**:
   - Click "Add Key" → "Create new key"
   - Choose JSON format
   - Download and save securely
5. **Update your deployment**:
   - Save new key as `config/gee-service-account.json` (locally only, NOT in git)
   - Update `GOOGLE_APPLICATION_CREDENTIALS` in production environment
   - Restart backend service

**Why:** The old service account private key was removed from git, but must be rotated to prevent any unauthorized access.

---

### **2. Change Meteomatics API Credentials** 🌤️

**What to do:**
1. Log in to [Meteomatics Account](https://www.meteomatics.com/)
2. Navigate to Account Settings → API Credentials
3. **Generate new password** for user: `nationaluniversityofsciencesandtechnologyislamabad_faisal_muhammadusman`
   - Or create a new API user entirely
4. **Update your deployment**:
   - Set new `METEOMATICS_USERNAME` in environment variables
   - Set new `METEOMATICS_PASSWORD` in environment variables
   - Restart backend service

**Why:** Old credentials (`Y3qae00wr7QP57Wf4VFD`) were hardcoded in `settings.py` and must be rotated.

---

### **3. Generate New Django SECRET_KEY** 🔑

**What to do:**
1. Generate a new secret key:
   ```bash
   python -c 'from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())'
   ```
2. **Update your deployment**:
   - Set `SECRET_KEY` environment variable with new value
   - **NEVER** use the old fallback key from `settings.py`
   - Restart backend service

**Why:** Django SECRET_KEY is used for cryptographic signing. Must be unique and secret.

---

### **4. Change Database Password** 💾

**What to do:**
1. Connect to your PostgreSQL server
2. **Change postgres user password**:
   ```sql
   ALTER USER postgres WITH PASSWORD 'new-secure-password-here';
   ```
3. **Update your deployment**:
   - Set new `DB_PASSWORD` in environment variables
   - Update `DATABASE_URL` if using full connection string
   - Restart backend service

**Why:** Old password (`admin`) was in `docker-compose.yml` and is insecure.

---

### **5. Update CORS and Allowed Hosts** 🌐

**What to do:**
1. **Set production domains**:
   ```bash
   # Backend .env
   ALLOWED_HOSTS=your-backend-domain.railway.app,yourdomain.com
   CORS_ALLOWED_ORIGINS=https://your-frontend.vercel.app,https://yourdomain.com
   ```
2. **Remove localhost** from production configuration
3. Restart backend service

**Why:** Security - only allow requests from your actual frontend domain.

---

## 📋 POST-UPLOAD CHECKLIST

Use this checklist to verify all security actions are complete:

### **Before Making Repository Public:**
- [ ] Verified all `.env` files are in `.gitignore`
- [ ] Verified no service account JSON files in repository
- [ ] Confirmed `.gitignore` is comprehensive
- [ ] Reviewed git history for sensitive data (use `git log -p` to check)

### **After Uploading to GitHub:**
- [ ] ✅ Rotated Google Earth Engine service account key
- [ ] ✅ Changed Meteomatics API credentials
- [ ] ✅ Generated new Django SECRET_KEY
- [ ] ✅ Changed PostgreSQL database password
- [ ] ✅ Updated CORS_ALLOWED_ORIGINS with production domains
- [ ] ✅ Updated ALLOWED_HOSTS with production domains
- [ ] ✅ Removed DEBUG=True from production environment
- [ ] ✅ Enabled HTTPS settings (SESSION_COOKIE_SECURE, CSRF_COOKIE_SECURE)
- [ ] ✅ Configured production email for error notifications
- [ ] ✅ Tested backend API with new credentials
- [ ] ✅ Tested frontend connection to backend
- [ ] ✅ Verified all features work with new credentials

### **Production Security Best Practices:**
- [ ] Enable HTTPS on all domains
- [ ] Set up monitoring and logging
- [ ] Configure regular database backups
- [ ] Enable rate limiting on API endpoints
- [ ] Set up security headers (HSTS, CSP, etc.)
- [ ] Configure firewall rules
- [ ] Set up intrusion detection
- [ ] Regular dependency updates

---

## 🔍 How to Check Git History for Leaks

**Before making repository public**, scan git history:

```bash
# Search for potential secrets in git history
git log -p | grep -i "password\|secret\|key\|token" | less

# Search for specific patterns
git log -p | grep -E "METEOMATICS_PASSWORD|SECRET_KEY|private_key" | less

# List all files ever committed
git log --all --pretty=format: --name-only --diff-filter=A | sort -u | grep -E ".env|service-account"
```

**If you find sensitive data in git history:**

### **Option 1: Use BFG Repo-Cleaner (Recommended)**
```bash
# Install BFG
# Download from: https://rtyley.github.io/bfg-repo-cleaner/

# Remove files from history
bfg --delete-files agriprecsion-pakistan-80be9b93237e.json
bfg --delete-files gee-service-account.json
bfg --delete-files .env

# Clean up
git reflog expire --expire=now --all
git gc --prune=now --aggressive

# Force push (⚠️ WARNING: Destructive)
git push origin --force --all
```

### **Option 2: Start Fresh Repository**
```bash
# Create new clean repository without history
rm -rf .git
git init
git add .
git commit -m "Initial commit - AgriPrecision Pakistan"
git remote add origin https://github.com/YOUR-USERNAME/agriprecision-pakistan.git
git push -u origin main --force
```

---

## 🆘 If Credentials Were Exposed

**If you accidentally pushed sensitive credentials to GitHub:**

### **Immediate Actions (within 5 minutes):**
1. **Delete the repository** from GitHub immediately
2. **Rotate ALL credentials** listed above
3. **Review access logs** for unauthorized usage
4. Clean git history and re-push

### **If Exposed for Longer:**
1. **Rotate ALL credentials** immediately
2. **Review Google Cloud logs** for unauthorized Earth Engine API usage
3. **Check Meteomatics billing** for unusual API calls
4. **Review database logs** for unauthorized access
5. **Consider contacting security teams** of affected services
6. **Monitor for unauthorized usage** for at least 30 days

---

## 📞 Support & Questions

If you have questions about security:
- Review Django Security Checklist: https://docs.djangoproject.com/en/5.2/howto/deployment/checklist/
- Google Earth Engine Security: https://developers.google.com/earth-engine/guides/service_account
- OWASP Top 10: https://owasp.org/www-project-top-ten/

---

## ✅ Final Verification

**Before deploying to production**, run this verification:

```bash
# Backend health check
curl https://your-backend.railway.app/api/health/

# Test authentication
curl -X POST https://your-backend.railway.app/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{"username": "testuser", "password": "testpass"}'

# Verify Earth Engine works with new credentials
curl -X POST https://your-backend.railway.app/api/gee/test-connection/ \
  -H "Authorization: Token YOUR_TOKEN"
```

---

## 🎯 Remember

**Security is an ongoing process, not a one-time task.**

- Regularly review access logs
- Keep dependencies updated
- Monitor for security advisories
- Rotate credentials periodically (every 90 days recommended)
- Use environment variables, never hardcode secrets
- Enable two-factor authentication on all services
- Regularly audit your security practices

---

**✅ Once all actions are complete, you can safely deploy to production and share your GitHub repository in your portfolio.**

**🔒 Keep this document for future reference when rotating credentials.**
